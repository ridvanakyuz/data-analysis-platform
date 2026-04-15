import React from 'react';

function getColor(value) {
  if (value === null || value === undefined) return '#2d3748';
  const abs = Math.abs(value);
  if (abs >= 0.8) return value > 0 ? '#166534' : '#7f1d1d';
  if (abs >= 0.6) return value > 0 ? '#166534cc' : '#7f1d1dcc';
  if (abs >= 0.4) return value > 0 ? '#1e40af88' : '#92400e88';
  if (abs >= 0.2) return value > 0 ? '#1e3a5f44' : '#1e3a5f44';
  return '#2d374855';
}

function getTextColor(value) {
  if (value === null || value === undefined) return 'var(--text-muted)';
  const abs = Math.abs(value);
  if (abs >= 0.4) return 'white';
  return 'var(--text)';
}

export default function CorrelationPanel({ correlation }) {
  if (!correlation || !correlation.columns?.length) {
    return <p style={{ color: 'var(--text-muted)' }}>Korelasyon hesaplaması için en az 2 sayısal sütun gereklidir.</p>;
  }

  const { matrix, columns } = correlation;

  return (
    <div className="fade-in">
      <div className="card" style={{ marginBottom: '1rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
          <h3 style={{ fontSize: '1rem', fontWeight: 600 }}>Korelasyon Matrisi (Pearson)</h3>
          <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
            <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Güçlü negatif</span>
            <div style={{ display: 'flex', gap: 2 }}>
              {[-1, -0.7, -0.4, -0.1, 0.1, 0.4, 0.7, 1].map((v) => (
                <div key={v} style={{ width: 20, height: 16, background: getColor(v), borderRadius: 2 }} />
              ))}
            </div>
            <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Güçlü pozitif</span>
          </div>
        </div>
        <div style={{ overflowX: 'auto' }}>
          <table style={{ borderCollapse: 'separate', borderSpacing: 3, fontSize: '0.78rem' }}>
            <thead>
              <tr>
                <th style={{ padding: '0.4rem 0.6rem', textAlign: 'right', border: 'none' }}></th>
                {columns.map((col) => (
                  <th key={col} style={{ padding: '0.4rem 0.3rem', border: 'none', fontWeight: 600, color: 'var(--text-muted)', whiteSpace: 'nowrap', maxWidth: 80, overflow: 'hidden', textOverflow: 'ellipsis' }}>
                    {col.length > 10 ? col.slice(0, 10) + '…' : col}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {columns.map((rowCol) => (
                <tr key={rowCol}>
                  <td style={{ padding: '0.4rem 0.6rem', textAlign: 'right', fontWeight: 600, color: 'var(--text-muted)', whiteSpace: 'nowrap', border: 'none' }}>
                    {rowCol.length > 14 ? rowCol.slice(0, 14) + '…' : rowCol}
                  </td>
                  {columns.map((colCol) => {
                    const val = matrix[rowCol]?.[colCol];
                    const isDiag = rowCol === colCol;
                    return (
                      <td
                        key={colCol}
                        title={`${rowCol} ↔ ${colCol}: ${val}`}
                        style={{
                          padding: '0.5rem 0.3rem',
                          textAlign: 'center',
                          background: isDiag ? 'var(--bg-card2)' : getColor(val),
                          color: isDiag ? 'var(--text-muted)' : getTextColor(val),
                          borderRadius: 4,
                          border: 'none',
                          minWidth: 52,
                          fontWeight: isDiag ? 400 : Math.abs(val ?? 0) > 0.5 ? 700 : 500,
                        }}
                      >
                        {val !== null && val !== undefined ? val.toFixed(2) : '—'}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Güçlü korelasyonlar özeti */}
      <div className="card">
        <h3 style={{ fontSize: '1rem', fontWeight: 600, marginBottom: '0.75rem' }}>Güçlü Korelasyonlar (|r| ≥ 0.7)</h3>
        {(() => {
          const strong = [];
          for (let i = 0; i < columns.length; i++) {
            for (let j = i + 1; j < columns.length; j++) {
              const val = matrix[columns[i]]?.[columns[j]];
              if (val !== null && val !== undefined && Math.abs(val) >= 0.7) {
                strong.push({ col1: columns[i], col2: columns[j], val });
              }
            }
          }
          if (strong.length === 0) {
            return <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Güçlü korelasyon bulunamadı.</p>;
          }
          return (
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {strong.map(({ col1, col2, val }) => (
                <div key={`${col1}-${col2}`} style={{
                  background: val > 0 ? 'rgba(34,197,94,0.1)' : 'rgba(239,68,68,0.1)',
                  border: `1px solid ${val > 0 ? 'var(--success)' : 'var(--danger)'}44`,
                  borderRadius: 8, padding: '0.4rem 0.75rem', fontSize: '0.8rem',
                }}>
                  <strong>{col1}</strong> ↔ <strong>{col2}</strong>
                  <span style={{ marginLeft: '0.5rem', color: val > 0 ? 'var(--success)' : 'var(--danger)', fontWeight: 700 }}>
                    {val.toFixed(3)}
                  </span>
                </div>
              ))}
            </div>
          );
        })()}
      </div>
    </div>
  );
}
