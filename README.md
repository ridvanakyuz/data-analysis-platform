# Data Analysis Platform

CSV, Excel ve JSON dosyalarını yükleyip tarayıcı üzerinden analiz edebileceğiniz, grafikler oluşturabileceğiniz ve PDF rapor üretebileceğiniz tam yığın (full-stack) bir veri analizi uygulaması.

---

## Teknoloji Yığını

| Katman    | Teknoloji                                   |
|-----------|---------------------------------------------|
| Frontend  | React 18, Recharts, Axios, TanStack Query   |
| Backend   | Python / Flask, Pandas, NumPy, Matplotlib   |
| Raporlama | ReportLab, Seaborn, Pillow                  |

---

## Özellikler

- CSV / Excel / JSON dosyası yükleme (maks. 50 MB)
- Otomatik istatistiksel analiz (ortalama, medyan, std sapma, korelasyon…)
- İnteraktif grafikler (çubuk, çizgi, pasta, serpilme)
- Türkçe ve İngilizce PDF rapor dışa aktarımı
- Sürükle-bırak dosya yükleme arayüzü

---

## Kurulum

### Gereksinimler

- Python 3.10+
- Node.js 18+

### 1. Repo'yu klonlayın

```bash
git clone <repo-url>
cd data-analysis-platform
```

### 2. Backend

```bash
cd backend-data-analysis
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Backend `http://localhost:5000` adresinde çalışır.

### 3. Frontend

```bash
cd frontend-data-analysis
npm install
npm start
```

Frontend `http://localhost:3000` adresinde açılır ve istekleri otomatik olarak backend'e proxy'ler.

### Hızlı Başlatma (Windows)

Proje kök dizinindeki bat dosyalarını kullanabilirsiniz:

```
start_backend.bat
start_frontend.bat
```

---

## Proje Yapısı

```
data-analysis-platform/
├── backend-data-analysis/
│   ├── app.py              # Flask uygulama giriş noktası
│   ├── config.py           # Uygulama konfigürasyonu
│   ├── requirements.txt
│   ├── routes/             # API rotaları (upload, analysis, export)
│   ├── services/           # İş mantığı (analyzer, chart_generator, pdf_exporter)
│   ├── uploads/            # Yüklenen dosyalar (git'e dahil edilmez)
│   └── exports/            # Üretilen PDF'ler (git'e dahil edilmez)
├── frontend-data-analysis/
│   ├── public/
│   └── src/                # React bileşenleri ve sayfalar
├── start_backend.bat
├── start_frontend.bat
├── .gitignore
└── README.md
```

---

## API Uç Noktaları

| Method | Endpoint            | Açıklama                        |
|--------|---------------------|---------------------------------|
| POST   | `/api/upload`       | Dosya yükle                     |
| POST   | `/api/analyze`      | Yüklenen dosyayı analiz et      |
| POST   | `/api/export/pdf`   | PDF rapor oluştur ve indir      |

---

## Ortam Değişkenleri

Backend, proje kök dizininde bir `.env` dosyası arar (örnek):

```env
SECRET_KEY=guclu-bir-secret-key-girin
```

> `.env` dosyasını asla git'e commit etmeyin.

---

## Lisans

MIT
