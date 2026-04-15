import React, { useState } from 'react';
import { BarChart2, TrendingUp, Grid, Box, AlertTriangle } from 'lucide-react';
import { getHistogram, getScatter } from '../utils/api';

function ChartImage({ src, alt, caption }) {
  if (!src) return null;
  return (
    <div style={{ textAlign: 'center' }}>
      <img src={src} alt={alt} style={{ maxWidth: '100%', borderRadius: 8, border: '1px solid var(--border)' }} />
      {caption && <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: '0.4rem' }}>{caption}</p>}
    </div>
  );
}

function ChartSection({ title, icon: Icon, children }) {
  const [open, setOpen] = useState(true);
  return (
    <div className="card" style={{ marginBottom: '1rem' }}>
      <button
        onClick={() => setOpen((o) => !o)}
        style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', background: 'none', border: 'none', color: 'var(--text)', cursor: 'pointer', width: '100%', textAlign: 'left', padding: 0, marginBottom: open ? '1rem' : 0 }}
      >
        <Icon size={18} color="var(--accent)" />
        <span style={{ fontWeight: 600, fontSize: '1rem' }}>{title}</span>
        <span style={{ marginLeft: 'auto', color: 'var(--text-muted)', fontSize: '0.8rem' }}>{open ? '▲' : '▼'}</span>
      </button>
      {open && children}
    </div>
  );
}

export default function ChartsPanel({ charts, fileId, numericColumns, categoricalColumns }) {
  const [customHistCol, setCustomHistCol] = useState('');
  const [customHistChart, setCustomHistChart] = useState(null);
  const [scatterX, setScatterX] = useState('');
  const [scatterY, setScatterY] = useState('');
  const [customScatter, setCustomScatter] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchHistogram = async () => {
    if (!customHistCol) return;
    setLoading(true);
    try {
      const res = await getHistogram(fileId, customHistCol);
      setCustomHistChart(res.data.chart);
    } catch (e) {}
    setLoading(false);
  };

  const fetchScatter = async () => {
    if (!scatterX || !scatterY) return;
    setLoading(true);
    try {
      const res = await getScatter(fileId, scatterX, scatterY);
      setCustomScatter(res.data.chart);
    } catch (e) {}
    setLoading(false);
  };

  if (!charts) return <div style={{ color: 'var(--text-muted)' }}>Grafikler yükleniyor…</div>;

  return (
    <div className="fade-in">
      {/* Eksik değer */}
      {charts.missing_values && (
        <ChartSection title="Eksik Değer Analizi" icon={AlertTriangle}>
          <ChartImage src={charts.missing_values} alt="Eksik değerler" />
        </ChartSection>
      )}

      {/* Korelasyon ısı haritası */}
      {charts.correlation_heatmap && (
        <ChartSection title="Korelasyon Isı Haritası" icon={Grid}>
          <ChartImage src={charts.correlation_heatmap} alt="Korelasyon ısı haritası" />
        </ChartSection>
      )}

      {/* Boxplot */}
      {charts.boxplot && (
        <ChartSection title="Kutu Grafiği (Box Plot)" icon={Box}>
          <ChartImage src={charts.boxplot} alt="Box plot" />
        </ChartSection>
      )}

      {/* Scatter */}
      {charts.scatter && (
        <ChartSection title="Scatter Plot" icon={TrendingUp}>
          <ChartImage src={charts.scatter} alt="Scatter plot" />
        </ChartSection>
      )}

      {/* Histogramlar */}
      {charts.histograms && Object.keys(charts.histograms).length > 0 && (
        <ChartSection title="Dağılım Grafikleri (Histogram)" icon={BarChart2}>
          <div className="grid-2">
            {Object.entries(charts.histograms).map(([col, src]) => (
              <ChartImage key={col} src={src} alt={col} caption={col} />
            ))}
          </div>
        </ChartSection>
      )}

      {/* Bar charts */}
      {charts.bar_charts && Object.keys(charts.bar_charts).length > 0 && (
        <ChartSection title="Kategorik Frekans Grafikleri" icon={BarChart2}>
          <div className="grid-2">
            {Object.entries(charts.bar_charts).map(([col, src]) => (
              <ChartImage key={col} src={src} alt={col} caption={col} />
            ))}
          </div>
        </ChartSection>
      )}

      {/* Özel histogram */}
      {numericColumns?.length > 0 && (
        <div className="card">
          <h3 style={{ fontSize: '1rem', fontWeight: 600, marginBottom: '0.75rem' }}>Özel Histogram</h3>
          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '1rem' }}>
            <select
              value={customHistCol}
              onChange={(e) => setCustomHistCol(e.target.value)}
              style={{ flex: 1, minWidth: 160, background: 'var(--bg-card2)', color: 'var(--text)', border: '1px solid var(--border)', borderRadius: 6, padding: '0.5rem 0.75rem', fontSize: '0.875rem' }}
            >
              <option value="">Sütun seçin…</option>
              {numericColumns.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
            <button onClick={fetchHistogram} disabled={!customHistCol || loading} className="btn btn-primary">
              {loading ? <span className="spinner" /> : 'Oluştur'}
            </button>
          </div>
          {customHistChart && <ChartImage src={customHistChart} alt="Özel histogram" />}
        </div>
      )}

      {/* Özel scatter */}
      {numericColumns?.length >= 2 && (
        <div className="card">
          <h3 style={{ fontSize: '1rem', fontWeight: 600, marginBottom: '0.75rem' }}>Özel Scatter Plot</h3>
          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '1rem' }}>
            <select
              value={scatterX}
              onChange={(e) => setScatterX(e.target.value)}
              style={{ flex: 1, minWidth: 140, background: 'var(--bg-card2)', color: 'var(--text)', border: '1px solid var(--border)', borderRadius: 6, padding: '0.5rem 0.75rem', fontSize: '0.875rem' }}
            >
              <option value="">X ekseni…</option>
              {numericColumns.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
            <select
              value={scatterY}
              onChange={(e) => setScatterY(e.target.value)}
              style={{ flex: 1, minWidth: 140, background: 'var(--bg-card2)', color: 'var(--text)', border: '1px solid var(--border)', borderRadius: 6, padding: '0.5rem 0.75rem', fontSize: '0.875rem' }}
            >
              <option value="">Y ekseni…</option>
              {numericColumns.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
            <button onClick={fetchScatter} disabled={!scatterX || !scatterY || loading} className="btn btn-primary">
              {loading ? <span className="spinner" /> : 'Oluştur'}
            </button>
          </div>
          {customScatter && <ChartImage src={customScatter} alt="Özel scatter" />}
        </div>
      )}
    </div>
  );
}
