// Guarda a última versão do app para abrir sem internet. Com sinal, vale sempre a
// do site; sem sinal, a cópia. Só cuida da página e da lista de produtos: clima,
// mapa e nuvem passam direto.
const C="pulv-app-2", P=new URL("./",self.location).pathname, L=P+"agrofit.json";
const minha=u=>u.origin===self.location.origin&&(u.pathname===P||u.pathname===P+"index.html"||u.pathname===L);
self.addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>Promise.all([c.add(new Request(P,{cache:"reload"})),c.add(L).catch(()=>{})])).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{
 const u=new URL(e.request.url);
 if(e.request.method!=="GET"||!minha(u))return;
 e.respondWith((async()=>{
  const c=await caches.open(C), k=u.pathname===L?L:P;
  try{
   const r=await Promise.race([fetch(e.request),new Promise((_,no)=>setTimeout(()=>no(new Error("lento")),8000))]);
   if(r.ok)e.waitUntil(c.put(k,r.clone()));
   return r;
  }catch(x){return (await c.match(k))||fetch(e.request)}
 })());
});
