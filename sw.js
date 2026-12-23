// Service worker de Martona United.
// Cambiá VERSION en cada publicación: así la app instalada avisa que hay una versión nueva.
const VERSION = '3.18.1';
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
function kvDb(){return new Promise((res,rej)=>{const r=indexedDB.open('martona-aviso',1);r.onupgradeneeded=()=>r.result.createObjectStore('kv');r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error)})}
function kvOp(mode,fn){return kvDb().then(db=>new Promise((res,rej)=>{const tx=db.transaction('kv',mode),q=fn(tx.objectStore('kv'));tx.oncomplete=()=>{db.close();res(q&&q.result)};tx.onerror=()=>{db.close();rej(tx.error)}}))}
const kvGet=k=>kvOp('readonly',s=>s.get(k)),kvSet=(k,v)=>kvOp('readwrite',s=>s.put(v,k)),kvDel=k=>kvOp('readwrite',s=>s.delete(k));
let kvLogQ=Promise.resolve();function kvLog(who,m){kvLogQ=kvLogQ.then(async()=>{try{const a=(await kvGet('log'))||[];a.push(new Date().toTimeString().slice(0,8)+' '+who+' '+m);await kvSet('log',a.slice(-30))}catch(_){}});return kvLogQ}
const swLog=m=>kvLog('SW',m);
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (_) { d = { title: 'Martona United', body: e.data && e.data.text() }; }
  const guardar = async () => { await swLog('push recibido ' + (d.image ? 'con imagen' : 'sin imagen')); try {
    const j = { image: d.image || '', title: d.title || '', t: Date.now(), sw: VERSION };
    await kvSet('ultimo-push', j);
    if (d.image) await kvSet('aviso-pendiente', j);
    if (d.image) for (const w of await clients.matchAll({ type: 'window', includeUncontrolled: true })) if (w.visibilityState === 'visible') w.postMessage({ tipo: 'aviso-img', image: d.image, title: d.title || '' });
    await swLog('push guardado');
  } catch (err) { await swLog('error al guardar: ' + (err && err.message)); } };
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
    await swLog('toque en notificación ' + (nd.image ? 'con imagen' : 'sin imagen'));
    // dejamos la imagen pendiente en caché: la app la busca al volver a primer plano (iPhone no siempre entrega el mensaje)
    if (nd.image) { try { await kvSet('aviso-pendiente', { image: nd.image, title: nd.title || '', t: Date.now() }); } catch (err) { await swLog('error al guardar pendiente: ' + (err && err.message)); } }
    const all = await clients.matchAll({ type: 'window', includeUncontrolled: true });
    await swLog('ventanas abiertas: ' + all.length);
    for (const c of all) if (c.url.startsWith(self.registration.scope)) {
      try { await c.focus(); await swLog('enfocada y mensaje enviado'); } catch (err) { await swLog('focus falló: ' + (err && err.message)); }
      if (nd.image) c.postMessage({ tipo: 'aviso-img', image: nd.image, title: nd.title || '' });
      return;
    }
    await swLog('abro ventana nueva');
    await clients.openWindow(u.href);
  })());
});
