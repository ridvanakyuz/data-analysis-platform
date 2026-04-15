import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 120000,
});

export const uploadFile = (file, onProgress) => {
  const formData = new FormData();
  formData.append('file', file);
  return api.post('/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
    onUploadProgress: (e) => {
      if (onProgress) onProgress(Math.round((e.loaded * 100) / e.total));
    },
  });
};

export const analyzeFile = (fileId) =>
  api.get(`/analyze/${fileId}`);

export const getCharts = (fileId) =>
  api.get(`/charts/${fileId}`);

export const getHistogram = (fileId, column, bins = 30) =>
  api.get(`/chart/histogram/${fileId}`, { params: { column, bins } });

export const getScatter = (fileId, x, y) =>
  api.get(`/chart/scatter/${fileId}`, { params: { x, y } });

/**
 * PDF indir.
 * Dosya adını önce sunucunun Content-Disposition header'ından okur.
 * Header yoksa veya boşsa kendi oluşturduğu güvenli adı kullanır.
 */
export const exportPdf = async (fileId, originalName, lang = 'tr') => {
  const response = await api.post(
    `/export/pdf/${fileId}`,
    { original_name: originalName, lang },
    { responseType: 'blob' }
  );

  // ── Dosya adını belirle ─────────────────────────────────────────────────
  let filename = _filenameFromHeader(response.headers['content-disposition']);
  if (!filename) {
    // Fallback: yüklenen dosya adından türet
    const base   = (originalName || 'veri').replace(/\.[^.]+$/, '');
    const suffix = lang === 'en' ? 'report' : 'rapor';
    filename = `analiz_${suffix}_${base}.pdf`;
  }

  // ── Tarayıcıda indirme başlat ───────────────────────────────────────────
  const blobUrl = window.URL.createObjectURL(
    new Blob([response.data], { type: 'application/pdf' })
  );
  const link = document.createElement('a');
  link.href     = blobUrl;
  link.download = filename;
  document.body.appendChild(link);   // DOM'a ekle — tarayıcı zorunlu kılar
  link.click();
  document.body.removeChild(link);
  // Küçük gecikme: indirme başlamadan önce URL silinmesin
  setTimeout(() => window.URL.revokeObjectURL(blobUrl), 1500);
};

/** Content-Disposition başlığından dosya adını çıkarır. */
function _filenameFromHeader(header) {
  if (!header) return null;
  // RFC 5987: filename*=UTF-8''...
  const utf8Match = header.match(/filename\*=UTF-8''([^;]+)/i);
  if (utf8Match) {
    try { return decodeURIComponent(utf8Match[1].trim()); } catch (_) { /* devam */ }
  }
  // Klasik: filename="..."
  const plainMatch = header.match(/filename="?([^";\n]+)"?/i);
  if (plainMatch) return plainMatch[1].trim();
  return null;
}

export default api;
