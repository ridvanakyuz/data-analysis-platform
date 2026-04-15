import React from 'react';
import { Database, Columns, AlertTriangle, Hash } from 'lucide-react';

function StatCard({ icon: Icon, label, value, color = 'var(--accent)' }) {
  return (
    <div className="card" style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
      <div style={{ background: `${color}22`, borderRadius: 8, padding: '0.75rem' }}>
        <Icon size={22} color={color} />
      </div>
      <div>
        <div style={{ fontSize: '1.5rem', fontWeight: 700 }}>{value}</div>
        <div style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>{label}</div>
      </div>
    </div>
  );
}

export default function SummaryPanel({ summary }) {
  if (!summary) return null;

  const totalMissing = Object.values(summary.missing_values || {}).reduce((a, b) => a + b, 0);

  return (
    <div className="fade-in">
      <div className="grid-4" style={{ marginBottom: '1.5rem' }}>
        <StatCard icon={Database} label="Toplam Satır" value={summary.row_count?.toLocaleString()} />
        <StatCard icon={Columns} label="Toplam Sütun" value={summary.column_count} />
        <StatCard icon={Hash} label="Sayısal Sütun" value={summary.numeric_columns?.length ?? 0} color="var(--success)" />
        <StatCard icon={AlertTriangle} label="Eksik Değer" value={totalMissing.toLocaleString()} color={totalMissing > 0 ? 'var(--warning)' : 'var(--success)'} />
      </div>

      {/* Sütun tipleri */}
      <div className="card" style={{ marginBottom: '1rem' }}>
        <h3 style={{ marginBottom: '1rem', fontSize: '1rem', fontWeight: 600 }}>Sütun Detayları</h3>
        <div style={{ overflowX: 'auto' }}>
          <table>
            <thead>
              <tr>
                <th>Sütun Adı</th>
                <th>Veri Tipi</th>
                <th>Eksik</th>
                <th>Eksik %</th>
                <th>Kategori</th>
              </tr>
            </thead>
            <tbody>
              {summary.columns?.map((col) => {
                const isNumeric = summary.numeric_columns?.includes(col);
                const missingCount = summary.missing_values?.[col] ?? 0;
                const missingPct = summary.missing_percentage?.[col] ?? 0;
                return (
                  <tr key={col}>
                    <td><code style={{ color: 'var(--accent)', fontSize: '0.8rem' }}>{col}</code></td>
                    <td style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>{summary.dtypes?.[col]}</td>
                    <td>{missingCount > 0 ? <span style={{ color: 'var(--warning)' }}>{missingCount}</span> : <span style={{ color: 'var(--success)' }}>0</span>}</td>
                    <td>{missingPct > 0 ? <span style={{ color: missingPct > 20 ? 'var(--danger)' : 'var(--warning)' }}>{missingPct}%</span> : '—'}</td>
                    <td>
                      <span className={`badge ${isNumeric ? 'badge-blue' : 'badge-orange'}`}>
                        {isNumeric ? 'Sayısal' : 'Kategorik'}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      {/* Önizleme */}
      {summary.preview?.length > 0 && (
        <div className="card">
          <h3 style={{ marginBottom: '1rem', fontSize: '1rem', fontWeight: 600 }}>İlk 10 Satır</h3>
          <div style={{ overflowX: 'auto' }}>
            <table>
              <thead>
                <tr>
                  {summary.columns?.map((col) => <th key={col}>{col}</th>)}
                </tr>
              </thead>
              <tbody>
                {summary.preview.map((row, i) => (
                  <tr key={i}>
                    {summary.columns?.map((col) => (
                      <td key={col} style={{ fontSize: '0.8rem', maxWidth: 150, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                        {row[col] === null || row[col] === undefined
                          ? <span style={{ color: 'var(--text-muted)', fontStyle: 'italic' }}>null</span>
                          : String(row[col])}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
