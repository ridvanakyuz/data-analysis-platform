import React, { useState, useEffect } from 'react';
import { BarChart2, FileText, TrendingUp, Table, Download, RefreshCw, Sun, Moon } from 'lucide-react';
import FileUpload from './components/FileUpload';
import SummaryPanel from './components/SummaryPanel';
import StatsPanel from './components/StatsPanel';
import CorrelationPanel from './components/CorrelationPanel';
import ChartsPanel from './components/ChartsPanel';
import { analyzeFile, getCharts, exportPdf } from './utils/api';

const TABS = {
  tr: [
    { id: 'summary',     label: 'Özet',        icon: Table },
    { id: 'stats',       label: 'İstatistikler', icon: TrendingUp },
    { id: 'correlation', label: 'Korelasyon',   icon: BarChart2 },
    { id: 'charts',      label: 'Grafikler',    icon: BarChart2 },
  ],
  en: [
    { id: 'summary',     label: 'Summary',     icon: Table },
    { id: 'stats',       label: 'Statistics',  icon: TrendingUp },
    { id: 'correlation', label: 'Correlation', icon: BarChart2 },
    { id: 'charts',      label: 'Charts',      icon: BarChart2 },
  ],
};

const UI = {
  tr: {
    appTitle:      'Veri Analizi Platformu',
    appSub:        'CSV · Excel · JSON',
    uploadTitle:   'Dosyanızı Yükleyin',
    uploadDesc:    'Analiz etmek istediğiniz CSV, Excel veya JSON dosyasını yükleyin. Sistem otomatik olarak istatistiksel analiz yapacak ve görselleştirecek.',
    analyzing:     'Analiz yapılıyor…',
    analyzingDesc: 'işleniyor, grafikler üretiliyor.',
    errorPrefix:   'Hata:',
    analyzeError:  'Analiz sırasında bir hata oluştu.',
    pdfError:      'PDF oluşturulurken hata: ',
    rows:          'satır',
    cols:          'sütun',
    numeric:       'sayısal',
    pdfBtn:        'PDF İndir',
    pdfLoading:    'Hazırlanıyor…',
    resetBtn:      'Sıfırla',
    footer:        'Veri Analizi Platformu · Flask + React + Pandas + Matplotlib',
  },
  en: {
    appTitle:      'Data Analysis Platform',
    appSub:        'CSV · Excel · JSON',
    uploadTitle:   'Upload Your File',
    uploadDesc:    'Upload a CSV, Excel, or JSON file you want to analyze. The system will automatically perform statistical analysis and visualize it.',
    analyzing:     'Analyzing…',
    analyzingDesc: 'is being processed, charts are being generated.',
    errorPrefix:   'Error:',
    analyzeError:  'An error occurred during analysis.',
    pdfError:      'Error generating PDF: ',
    rows:          'rows',
    cols:          'columns',
    numeric:       'numeric',
    pdfBtn:        'Download PDF',
    pdfLoading:    'Preparing…',
    resetBtn:      'Reset',
    footer:        'Data Analysis Platform · Flask + React + Pandas + Matplotlib',
  },
};

export default function App() {
  // ── State ──────────────────────────────────────────────────────────────────
  const [uploadInfo, setUploadInfo] = useState(null);
  const [analysis, setAnalysis]     = useState(null);
  const [charts, setCharts]         = useState(null);
  const [activeTab, setActiveTab]   = useState('summary');
  const [loading, setLoading]       = useState(false);
  const [exporting, setExporting]   = useState(false);
  const [error, setError]           = useState(null);

  // Tema: 'dark' | 'light'  — localStorage'dan oku, yoksa 'dark'
  const [theme, setTheme] = useState(
    () => localStorage.getItem('dap-theme') || 'dark'
  );

  // Dil: 'tr' | 'en'
  const [lang, setLang] = useState(
    () => localStorage.getItem('dap-lang') || 'tr'
  );

  const ui = UI[lang];

  // Tema değişince <html> data-theme güncelle ve kaydet
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('dap-theme', theme);
  }, [theme]);

  // Dil değişince kaydet
  useEffect(() => {
    localStorage.setItem('dap-lang', lang);
  }, [lang]);

  // ── Handlers ───────────────────────────────────────────────────────────────
  const handleUploadSuccess = async (info) => {
    setUploadInfo(info);
    setAnalysis(null);
    setCharts(null);
    setError(null);
    setLoading(true);

    try {
      const [analysisRes, chartsRes] = await Promise.all([
        analyzeFile(info.fileId),
        getCharts(info.fileId),
      ]);
      setAnalysis(analysisRes.data);
      setCharts(chartsRes.data);
      setActiveTab('summary');
    } catch (e) {
      setError(e?.response?.data?.error || ui.analyzeError);
    }
    setLoading(false);
  };

  const handleExport = async () => {
    if (!uploadInfo) return;
    setExporting(true);
    try {
      await exportPdf(uploadInfo.fileId, uploadInfo.originalName, lang);
    } catch (e) {
      alert(ui.pdfError + (e?.response?.data?.error || e.message));
    }
    setExporting(false);
  };

  const handleReset = () => {
    setUploadInfo(null);
    setAnalysis(null);
    setCharts(null);
    setError(null);
  };

  const toggleTheme = () => setTheme(t => t === 'dark' ? 'light' : 'dark');

  const tabs = TABS[lang];

  // ── Render ─────────────────────────────────────────────────────────────────
  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>

      {/* ── Header ────────────────────────────────────────────────────────── */}
      <header style={{
        background: 'var(--bg-card)',
        borderBottom: '1px solid var(--border)',
        padding: '0.75rem 2rem',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        position: 'sticky',
        top: 0,
        zIndex: 100,
        gap: '1rem',
      }}>
        {/* Logo + başlık */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', flexShrink: 0 }}>
          <div style={{
            background: 'linear-gradient(135deg, var(--accent), var(--accent2))',
            padding: '0.4rem',
            borderRadius: 8,
          }}>
            <BarChart2 size={22} color="white" />
          </div>
          <div>
            <h1 style={{ fontSize: '1.05rem', fontWeight: 700, lineHeight: 1 }}>
              {ui.appTitle}
            </h1>
            <p style={{ fontSize: '0.7rem', color: 'var(--text-muted)', marginTop: 2 }}>
              {ui.appSub}
            </p>
          </div>
        </div>

        {/* Sağ araç çubuğu */}
        <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center', flexWrap: 'wrap' }}>

          {/* Dil seçici */}
          <div className="lang-switch">
            <button
              className={lang === 'tr' ? 'active' : ''}
              onClick={() => setLang('tr')}
            >
              TR
            </button>
            <button
              className={lang === 'en' ? 'active' : ''}
              onClick={() => setLang('en')}
            >
              EN
            </button>
          </div>

          {/* Tema toggle */}
          <button
            className="theme-toggle"
            onClick={toggleTheme}
            title={theme === 'dark' ? 'Aydınlık moda geç' : 'Karanlık moda geç'}
          >
            {theme === 'dark'
              ? <Sun size={17} />
              : <Moon size={17} />
            }
          </button>

          {/* PDF + Sıfırla (yalnızca analiz varsa) */}
          {analysis && (
            <>
              <button
                onClick={handleExport}
                disabled={exporting}
                className="btn btn-success"
                style={{ fontSize: '0.85rem' }}
              >
                {exporting ? <span className="spinner" /> : <Download size={15} />}
                {exporting ? ui.pdfLoading : ui.pdfBtn}
              </button>
              <button
                onClick={handleReset}
                className="btn btn-secondary"
                style={{ fontSize: '0.85rem' }}
              >
                <RefreshCw size={15} /> {ui.resetBtn}
              </button>
            </>
          )}
        </div>
      </header>

      {/* ── Main ──────────────────────────────────────────────────────────── */}
      <main style={{
        flex: 1,
        maxWidth: 1400,
        margin: '0 auto',
        width: '100%',
        padding: '2rem',
      }}>

        {/* Upload */}
        {!uploadInfo && (
          <div style={{ maxWidth: 600, margin: '3rem auto' }}>
            <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
              <h2 style={{ fontSize: '1.8rem', fontWeight: 700, marginBottom: '0.5rem' }}>
                {ui.uploadTitle}
              </h2>
              <p style={{ color: 'var(--text-muted)' }}>{ui.uploadDesc}</p>
            </div>
            <FileUpload onUploadSuccess={handleUploadSuccess} lang={lang} />
          </div>
        )}

        {/* Yükleniyor */}
        {uploadInfo && loading && (
          <div style={{ textAlign: 'center', padding: '4rem' }}>
            <div className="spinner" style={{ width: 48, height: 48, margin: '0 auto 1.5rem', borderWidth: 3 }} />
            <h3 style={{ marginBottom: '0.5rem' }}>{ui.analyzing}</h3>
            <p style={{ color: 'var(--text-muted)' }}>
              "{uploadInfo.originalName}" {ui.analyzingDesc}
            </p>
          </div>
        )}

        {/* Hata */}
        {error && (
          <div style={{
            background: 'rgba(239,68,68,0.1)',
            border: '1px solid var(--danger)',
            borderRadius: 8,
            padding: '1rem 1.5rem',
            maxWidth: 600,
            margin: '2rem auto',
            color: 'var(--danger)',
          }}>
            <strong>{ui.errorPrefix}</strong> {error}
          </div>
        )}

        {/* Analiz sonuçları */}
        {analysis && !loading && (
          <div className="fade-in">

            {/* Dosya bilgisi */}
            <div style={{
              display: 'flex',
              alignItems: 'center',
              gap: '1rem',
              marginBottom: '1.5rem',
              padding: '0.75rem 1rem',
              background: 'var(--bg-card)',
              borderRadius: 8,
              border: '1px solid var(--border)',
              flexWrap: 'wrap',
            }}>
              <FileText size={18} color="var(--accent)" />
              <span style={{ fontWeight: 600 }}>{uploadInfo?.originalName}</span>
              <span className="badge badge-blue">
                {analysis.summary?.row_count?.toLocaleString()} {ui.rows}
              </span>
              <span className="badge badge-green">
                {analysis.summary?.column_count} {ui.cols}
              </span>
              <span className="badge badge-orange">
                {analysis.summary?.numeric_columns?.length} {ui.numeric}
              </span>
            </div>

            {/* Sekmeler */}
            <div className="tab-bar">
              {tabs.map(({ id, label, icon: Icon }) => (
                <button
                  key={id}
                  className={`tab ${activeTab === id ? 'active' : ''}`}
                  onClick={() => setActiveTab(id)}
                >
                  <Icon size={14} style={{ display: 'inline', marginRight: 5 }} />
                  {label}
                </button>
              ))}
            </div>

            {activeTab === 'summary'     && <SummaryPanel summary={analysis.summary} />}
            {activeTab === 'stats'       && (
              <StatsPanel
                stats={analysis.descriptive_stats}
                outliers={analysis.outliers}
              />
            )}
            {activeTab === 'correlation' && <CorrelationPanel correlation={analysis.correlation} />}
            {activeTab === 'charts'      && (
              <ChartsPanel
                charts={charts}
                fileId={uploadInfo?.fileId}
                numericColumns={analysis.summary?.numeric_columns}
                categoricalColumns={analysis.summary?.categorical_columns}
              />
            )}
          </div>
        )}
      </main>

      {/* ── Footer ────────────────────────────────────────────────────────── */}
      <footer style={{
        textAlign: 'center',
        padding: '1rem',
        color: 'var(--text-muted)',
        fontSize: '0.75rem',
        borderTop: '1px solid var(--border)',
      }}>
        {ui.footer}
      </footer>
    </div>
  );
}
