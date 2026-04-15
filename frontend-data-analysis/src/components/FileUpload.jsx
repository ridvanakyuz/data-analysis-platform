import React, { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { UploadCloud, FileText, X, CheckCircle, AlertCircle } from 'lucide-react';
import { uploadFile } from '../utils/api';

const ACCEPTED = {
  'text/csv': ['.csv'],
  'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
  'application/vnd.ms-excel': ['.xls'],
  'application/json': ['.json'],
};

export default function FileUpload({ onUploadSuccess }) {
  const [status, setStatus] = useState('idle'); // idle | uploading | success | error
  const [progress, setProgress] = useState(0);
  const [message, setMessage] = useState('');
  const [file, setFile] = useState(null);

  const onDrop = useCallback(async (accepted, rejected) => {
    if (rejected.length > 0) {
      setStatus('error');
      setMessage('Desteklenmeyen format. Lütfen CSV, Excel veya JSON yükleyin.');
      return;
    }
    const f = accepted[0];
    setFile(f);
    setStatus('uploading');
    setProgress(0);
    setMessage('');

    try {
      const res = await uploadFile(f, setProgress);
      setStatus('success');
      setMessage(`"${f.name}" başarıyla yüklendi.`);
      onUploadSuccess({ fileId: res.data.file_id, originalName: f.name });
    } catch (err) {
      setStatus('error');
      setMessage(err?.response?.data?.error || 'Yükleme sırasında bir hata oluştu.');
    }
  }, [onUploadSuccess]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: ACCEPTED,
    maxFiles: 1,
    maxSize: 50 * 1024 * 1024,
  });

  const reset = (e) => {
    e.stopPropagation();
    setStatus('idle');
    setProgress(0);
    setMessage('');
    setFile(null);
  };

  const borderColor = isDragActive
    ? 'var(--accent)'
    : status === 'error'
    ? 'var(--danger)'
    : status === 'success'
    ? 'var(--success)'
    : 'var(--border)';

  return (
    <div
      {...getRootProps()}
      style={{
        border: `2px dashed ${borderColor}`,
        borderRadius: 'var(--radius)',
        padding: '3rem 2rem',
        textAlign: 'center',
        cursor: 'pointer',
        transition: 'all 0.2s',
        background: isDragActive ? 'rgba(79,142,247,0.06)' : 'var(--bg-card)',
        position: 'relative',
      }}
    >
      <input {...getInputProps()} />

      {status === 'idle' && (
        <>
          <UploadCloud size={48} color="var(--accent)" style={{ margin: '0 auto 1rem' }} />
          <p style={{ fontSize: '1.1rem', fontWeight: 600, marginBottom: '0.5rem' }}>
            {isDragActive ? 'Dosyayı buraya bırakın' : 'CSV, Excel veya JSON yükleyin'}
          </p>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
            Sürükle & bırak veya tıklayarak seçin · Maks. 50 MB
          </p>
          <div style={{ display: 'flex', justifyContent: 'center', gap: '0.5rem', marginTop: '1rem' }}>
            {['.csv', '.xlsx', '.xls', '.json'].map((ext) => (
              <span key={ext} className="badge badge-blue">{ext}</span>
            ))}
          </div>
        </>
      )}

      {status === 'uploading' && (
        <>
          <div className="spinner" style={{ margin: '0 auto 1rem', width: 40, height: 40 }} />
          <p style={{ fontWeight: 600, marginBottom: '0.75rem' }}>Yükleniyor… {progress}%</p>
          <div style={{ background: 'var(--border)', borderRadius: 4, height: 6, overflow: 'hidden', maxWidth: 300, margin: '0 auto' }}>
            <div style={{ background: 'var(--accent)', height: '100%', width: `${progress}%`, transition: 'width 0.2s' }} />
          </div>
        </>
      )}

      {status === 'success' && (
        <>
          <CheckCircle size={48} color="var(--success)" style={{ margin: '0 auto 1rem' }} />
          <p style={{ fontWeight: 600, color: 'var(--success)', marginBottom: '0.5rem' }}>{message}</p>
          <button onClick={reset} className="btn btn-secondary" style={{ marginTop: '0.75rem' }}>
            <X size={14} /> Yeni dosya yükle
          </button>
        </>
      )}

      {status === 'error' && (
        <>
          <AlertCircle size={48} color="var(--danger)" style={{ margin: '0 auto 1rem' }} />
          <p style={{ fontWeight: 600, color: 'var(--danger)', marginBottom: '0.5rem' }}>{message}</p>
          <button onClick={reset} className="btn btn-secondary" style={{ marginTop: '0.75rem' }}>
            <X size={14} /> Tekrar dene
          </button>
        </>
      )}
    </div>
  );
}
