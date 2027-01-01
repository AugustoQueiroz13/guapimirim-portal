'use client';
import { useEffect, useState } from 'react';

export default function InstalarApp() {
  const [evento, setEvento] = useState<any>(null);
  const [visivel, setVisivel] = useState(false);

  useEffect(() => {
    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.register('/sw.js').catch(() => {});
    }
    const instalado = window.matchMedia('(display-mode: standalone)').matches;
    if (instalado) return;
    const aoInstalar = (e: any) => {
      e.preventDefault();
      setEvento(e);
      if (!sessionStorage.getItem('guia-instalar-fechado')) setVisivel(true);
    };
    window.addEventListener('beforeinstallprompt', aoInstalar);
    return () => window.removeEventListener('beforeinstallprompt', aoInstalar);
  }, []);

  if (!visivel || !evento) return null;

  return (
    <div style={{ position: 'fixed', left: 12, right: 12, bottom: 12, zIndex: 60, background: '#166534', color: '#fff', borderRadius: 14, padding: '12px 14px', display: 'flex', alignItems: 'center', gap: 10, boxShadow: '0 8px 24px rgba(0,0,0,.25)' }}>
      <div style={{ flex: 1, fontSize: 14, lineHeight: 1.35 }}>
        <strong>Instale o Guia Guapimirim</strong><br />
        Ícone na tela inicial e acesso rápido, até sem internet nas páginas já abertas.
      </div>
      <button
        onClick={async () => { evento.prompt(); await evento.userChoice; setVisivel(false); }}
        style={{ background: '#fff', color: '#166534', border: 0, borderRadius: 10, padding: '9px 14px', fontWeight: 700, cursor: 'pointer' }}
      >
        Instalar
      </button>
      <button
        aria-label="Fechar"
        onClick={() => { sessionStorage.setItem('guia-instalar-fechado', '1'); setVisivel(false); }}
        style={{ background: 'transparent', color: '#fff', border: 0, fontSize: 18, cursor: 'pointer', padding: 4 }}
      >
        ×
      </button>
    </div>
  );
}
