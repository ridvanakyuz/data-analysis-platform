import React, { useState } from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

function SkewnessIcon({ value }) {
  if (value === null || value === undefined) return <Minus size={14} color="var(--text-muted)" />;
  if (value > 0.5) return <TrendingUp size={14} color="var(--warning)" />;
  if (value < -0.5) return <TrendingDown size={14} color="var(--accent)" />;
  return <Minus size={14} color="var(--success)" />;
}

function StatRow({ label, value, highlight }) {
  return (
    <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem 0', borderBottom: '1px solid rgba(45,55,72,0.4)' }}>
      <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem' }}>{label}</span>
      <span style={{ fontWeight: 600, color: highlight || 'var(--text)', fontSize: '0.85rem' }}>
        {value === null || value === undefined ? '—' : typeof value === 'number' ? value.toLocaleString('tr-TR', { maximumFractionDigits: 4 }) : value}
      </span>
    </div>
  );
}

export default function StatsPanel({ stats, outliers }) {
  const [selected, setSelected] = useState(null);

  const columns = Object.keys(stats || {});
  if (columns.length === 0) return <p style={{ color: 'var(--text-muted)' }}>Sayısal sütun bulunamadı.</p>;

  const activeCol = selected || columns[0];
  const s = stats[activeCol];
  const o = outliers?.[activeCol];

  return (
    <div className="fade-in" style={{ display: 'grid', gridTemplateColumns: '220px 1fr', gap: '1rem' }}>
      {/* Sütun listesi */}
      <div className="card" style={{ padding: '0.75rem', alignSelf: 'start' }}>
        <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.5rem', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Sütunlar</p>
        {columns.map((col) => (
          <button
            key={col}
            onClick={() => setSelected(col)}
            style={{
              display: 'block', width: '100%', textAlign: 'left',
              padding: '0.5rem 0.75rem', borderRadius: 6, border: 'none',
              cursor: 'pointer', fontSize: '0.85rem', fontWeight: 500,
              background: activeCol === col ? 'rgba(79,142,247,0.15)' : 'transparent',
              color: activeCol === col ? 'var(--accent)' : 'var(--text)',
              marginBottom: '0.2rem', transition: 'all 0.15s',
            }}
          >
            {col}
          </button>
        ))}
      </div>

      {/* İstatistik detay */}
      <div>
        <div className="card" style={{ marginBottom: '1rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1rem' }}>
            <h3 style={{ fontSize: '1rem', fontWeight: 700 }}>{activeCol}</h3>
            <SkewnessIcon value={s?.skewness} />
            {s?.skewness !== null && s?.skewness !== undefined && (
              <span className="badge badge-orange" style={{ fontSize: '0.7rem' }}>
                {Math.abs(s.skewness) > 0.5 ? (s.skewness > 0 ? 'Sağa çarpık' : 'Sola çarpık') : 'Simetrik'}
              </span>
            )}
          </div>

          <div className="grid-2">
            <div>
              <StatRow label="Gözlem Sayısı" value={s?.count} />
              <StatRow label="Ortalama" value={s?.mean} highlight="var(--accent)" />
              <StatRow label="Standart Sapma" value={s?.std} />
              <StatRow label="Varyans" value={s?.variance} />
              <StatRow label="Çarpıklık (Skewness)" value={s?.skewness} />
              <StatRow label="Basıklık (Kurtosis)" value={s?.kurtosis} />
            </div>
            <div>
              <StatRow label="Minimum" value={s?.min} highlight="var(--danger)" />
              <StatRow label="Q1 (%25)" value={s?.q25} />
              <StatRow label="Medyan (%50)" value={s?.median} highlight="var(--success)" />
              <StatRow label="Q3 (%75)" value={s?.q75} />
              <StatRow label="Maksimum" value={s?.max} highlight="var(--warning)" />
              <StatRow label="IQR" value={s?.q75 && s?.q25 ? (s.q75 - s.q25).toFixed(4) : null} />
            </div>
          </div>
        </div>

        {/* Outlier bilgisi */}
        {o && (
          <div className="card">
            <h3 style={{ fontSize: '1rem', fontWeight: 600, marginBottom: '1rem' }}>Aykırı Değer Analizi</h3>
            <div className="grid-2">
              <div>
                <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.5rem', fontWeight: 600 }}>IQR Yöntemi</p>
                <StatRow label="Tespit Edilen" value={o.iqr?.count} highlight={o.iqr?.count > 0 ? 'var(--warning)' : undefined} />
                <StatRow label="Yüzdesi" value={`${o.iqr?.percentage}%`} />
                <StatRow label="Alt Sınır" value={o.iqr?.lower_bound} />
                <StatRow label="Üst Sınır" value={o.iqr?.upper_bound} />
              </div>
              <div>
                <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.5rem', fontWeight: 600 }}>Z-Score Yöntemi (|z|&gt;3)</p>
                <StatRow label="Tespit Edilen" value={o.zscore?.count} highlight={o.zscore?.count > 0 ? 'var(--warning)' : undefined} />
                <StatRow label="Yüzdesi" value={`${o.zscore?.percentage}%`} />
                {o.iqr?.values?.length > 0 && (
                  <div style={{ marginTop: '0.5rem' }}>
                    <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginBottom: '0.35rem' }}>Örnek değerler:</p>
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.3rem' }}>
                      {o.iqr.values.slice(0, 8).map((v, i) => (
                        <span key={i} className="badge badge-red" style={{ fontSize: '0.72rem' }}>{v}</span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
