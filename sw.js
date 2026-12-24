/* 仓颉 service worker — 同源 network-first，Google Fonts cache-first */
const C = "cangjie-v7";
const CORE = ["./", "./index.html", "./manifest.webmanifest",
              "./icon-192.png", "./icon-512.png", "./apple-touch-icon.png"];
const FONTS = ["fonts.googleapis.com", "fonts.gstatic.com"];

self.addEventListener("install", e => {
  self.skipWaiting();
  e.waitUntil(caches.open(C).then(c => c.addAll(CORE)).catch(() => {}));
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
      .catch(() => {})
  );
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  let u;
  try { u = new URL(req.url); } catch (_) { return; }
  if (u.protocol !== "http:" && u.protocol !== "https:") return;

  if (FONTS.indexOf(u.hostname) >= 0) {
    e.respondWith(
      caches.match(req).then(hit => hit || fetch(req).then(r => {
        const cp = r.clone();
        caches.open(C).then(c => c.put(req, cp)).catch(() => {});
        return r;
      }).catch(() => hit))
    );
    return;
  }
  if (u.origin !== self.location.origin) return;

  e.respondWith(
    fetch(req).then(r => {
      const cp = r.clone();
      caches.open(C).then(c => c.put(req, cp)).catch(() => {});
      return r;
    }).catch(() => caches.match(req).then(m => m || caches.match("./index.html")))
  );
});
