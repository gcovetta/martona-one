// Service worker de Martona United.
// Cambiá VERSION en cada publicación: así la app instalada avisa que hay una versión nueva.
const VERSION = '3.1.7';
const CACHE = 'martona-' + VERSION;
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/apple-touch-icon.png', './icons/icon-192.png', './icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)));
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== CACHE && k !== 'martona-aviso') await caches.delete(k);
    await self.clients.claim();
  })());
});

self.addEventListener('message', e => {
  if (e.data === 'SKIP_WAITING') self.skipWaiting();
  if (e.data === 'VERSION' && e.ports && e.ports[0]) e.ports[0].postMessage(VERSION);
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Supabase (datos en vivo) nunca pasa por la caché
  if (url.hostname.endsWith('supabase.co')) return;
  if (url.origin === location.origin) {
    // la app: primero la red, si no hay señal lo último guardado
    e.respondWith((async () => {
      try {
        const res = await fetch(req, { cache: 'no-cache' });
        if (res.ok) (await caches.open(CACHE)).put(req, res.clone());
        return res;
      } catch (_) {
        return (await caches.match(req, { ignoreSearch: true })) || (await caches.match('./index.html'));
      }
    })());
    return;
  }
  // librerías y fuentes: lo guardado al instante y se refresca por detrás
  if (/cdn\.jsdelivr\.net|fonts\.(googleapis|gstatic)\.com/.test(url.hostname)) {
    e.respondWith((async () => {
      const c = await caches.open(CACHE);
      const hit = await c.match(req);
      const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    })());
  }
});

// ---- notificaciones (avisos importantes) ----
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (_) { d = { title: 'Martona United', body: e.data && e.data.text() }; }
  const guardar = async () => { try {
    const c = await caches.open('martona-aviso'), j = { image: d.image || '', title: d.title || '', t: Date.now(), sw: VERSION };
    await c.put('./ultimo-push', new Response(JSON.stringify(j)));
    if (d.image) await c.put('./aviso-pendiente', new Response(JSON.stringify(j)));
    if (d.image) for (const w of await clients.matchAll({ type: 'window', includeUncontrolled: true })) if (w.visibilityState === 'visible') w.postMessage({ tipo: 'aviso-img', image: d.image, title: d.title || '' });
  } catch (_) {} };
  e.waitUntil(guardar().then(() => self.registration.showNotification(d.title || 'Martona United', {
    body: d.body || '', tag: d.tag || 'aviso', renotify: true,
    icon: './icons/icon-192.png?v=3', badge: './icons/icon-192.png?v=3', data: { url: d.url || './', image: d.image || '', title: d.title || '' }, ...(d.image ? { image: d.image } : {})
  })));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const nd = e.notification.data || {};
  const u = new URL(nd.url || './', self.registration.scope);
  if (nd.image) u.searchParams.set('img', nd.image);
  e.waitUntil((async () => {
    // dejamos la imagen pendiente en caché: la app la busca al volver a primer plano (iPhone no siempre entrega el mensaje)
    if (nd.image) { try { const c = await caches.open('martona-aviso'); await c.put('./aviso-pendiente', new Response(JSON.stringify({ image: nd.image, title: nd.title || '', t: Date.now() }), { headers: { 'Content-Type': 'application/json' } })); } catch (_) {} }
    const all = await clients.matchAll({ type: 'window', includeUncontrolled: true });
    for (const c of all) if (c.url.startsWith(self.registration.scope)) {
      await c.focus();
      if (nd.image) c.postMessage({ tipo: 'aviso-img', image: nd.image, title: nd.title || '' });
      return;
    }
    await clients.openWindow(u.href);
  })());
});
