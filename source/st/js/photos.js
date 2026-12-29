/* काम की फोटो: फ़ोन के बड़े स्टोर (IndexedDB) में रहती हैं, ताकि बाकी हिसाब की जगह न भरे।
   DAYS दिन बाद फोटो अपने आप हट जाती है; काम और उसका टिक वैसा ही रहता है। */
import {store} from './store.js';
import {cloud} from './cloud.js';
export const DAYS=7;
/* स्क्रीन पर फोटो का छोटा पता (blob) रहता है, पूरा data नहीं: नहीं तो हर टच पर लाखों अक्षर दोबारा बनते */
const mem=new Map();let dbp;
const small=u=>{if(!u?.startsWith('data:'))return u||'';try{const [h,b]=u.split(','),s=atob(b),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return URL.createObjectURL(new Blob([a],{type:/data:([^;]+)/.exec(h)[1]}))}catch{return u}};
const whole=async u=>{if(!u?.startsWith('blob:'))return u||'';const b=await (await fetch(u)).blob();return new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result);r.onerror=no;r.readAsDataURL(b)})};
const db=()=>dbp??=new Promise((ok,no)=>{const r=indexedDB.open('prachi-photos',1);r.onupgradeneeded=()=>r.result.createObjectStore('p');r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});
const tx=async(mode,f)=>{const d=await db();return new Promise((ok,no)=>{const t=d.transaction('p',mode),q=f(t.objectStore('p'));t.oncomplete=()=>ok(q?.result);t.onerror=t.onabort=()=>no(t.error)})};
/* फोटो phone में ही रख ली जाती है: हर बार app खोलने पर इंटरनेट से दोबारा नहीं उतरती। लॉगआउट पर मिट जाती है। */
const live=()=>cloud&&!store.demo,keepIt=(id,o)=>tx('readwrite',s=>s.put({t:Date.now(),...o},id)).catch(()=>{});
let tell=0;const ping=()=>{tell||=setTimeout(()=>{tell=0;dispatchEvent(new Event('data'))},150)};
export async function savePic(id,url,t,sid){if(!store.demo){if(live()){cloud.savePic(id,url,t,sid).catch(()=>store.onfail());keepIt(id,{url,t})}else await tx('readwrite',s=>s.put({url,t},id))}if(!mem.get(id))mem.set(id,small(url))}
/* एक साथ 4 से ज़्यादा फोटो नहीं उतरतीं, ताकि phone अटके नहीं */
let run=0;const wait=[];const slot=async f=>{if(run>=4)await new Promise(r=>wait.push(r));run++;try{return await f()}finally{run--;wait.shift()?.()}};
const load=async id=>{const r=await tx('readonly',s=>s.get(id)).catch(()=>null);if(r?.url||!live())return r?.url||'';const url=await slot(()=>cloud.getPic(id));if(url)keepIt(id,{url});return url||''};
const later=(m,id)=>setTimeout(()=>{if(!m.get(id)){m.delete(id);ping()}},15000);
/* मिल गई तो पता देता है, नहीं तो लाकर स्क्रीन ताज़ा करता है */
export function pic(id){if(!mem.has(id)){mem.set(id,'');load(id).then(u=>{if(u){mem.set(id,small(u));ping()}else if(live())later(mem,id)}).catch(()=>later(mem,id))}return mem.get(id)}
/* लिस्ट के लिए छोटी फोटो: पूरी फोटो 78 के डिब्बे में लगाने से phone भारी चलता था */
const tiny=new Map();
const cut=async b=>{const m=await createImageBitmap(b),k=Math.max(200/m.width,200/m.height,0),c=document.createElement('canvas');c.width=Math.round(m.width*Math.min(1,k));c.height=Math.round(m.height*Math.min(1,k));const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(m,0,0,c.width,c.height);m.close?.();return new Promise((ok,no)=>c.toBlob(v=>v?ok(v):no(),'image/jpeg',.75))};
export function thumbOf(id){if(!tiny.has(id)){tiny.set(id,'');(async()=>{const h=store.demo?null:await tx('readonly',s=>s.get('s:'+id)).catch(()=>null);let b=h?.b;if(!b){const u=mem.get(id)||small(await load(id));if(!u)return live()&&later(tiny,id);
  try{b=await cut(await (await fetch(u)).blob());if(!store.demo)keepIt('s:'+id,{b})}catch{tiny.set(id,u);return ping()}if(u!==mem.get(id))URL.revokeObjectURL(u)}
 tiny.set(id,URL.createObjectURL(b));ping()})().catch(()=>later(tiny,id))}return tiny.get(id)}
/* लॉगआउट: phone में रखी फोटो भी हटाओ */
export function wipe(){for(const m of [mem,tiny]){for(const u of m.values())if(u?.startsWith?.('blob:'))URL.revokeObjectURL(u);m.clear()}if(cloud)tx('readwrite',s=>s.clear()).catch(()=>{})}
export function purge(){if(store.demo)return;const cut=Date.now()-DAYS*864e5;let n=0;if(!cloud)
 for(const l of Object.values(store.DB.logs)){for(const k of ['a','z'])if(l[k]&&l[k].t<cut){mem.delete(l[k].id);delete l[k];n++}
  if(l.p&&new Date(l.date+'T12:00').getTime()<cut){delete l.p;n++}}
 if(n)store.save();
 tx('readwrite',s=>{const r=s.openCursor();r.onsuccess=()=>{const c=r.result;if(!c)return;if(c.value.t<cut)c.delete();c.continue()}}).catch(()=>{})}
/* फोटो का data: स्क्रीन पर न आई हो तो लाकर */
export const got=async id=>(mem.get(id)&&await whole(mem.get(id)))||await load(id);
export const hold=(id,url)=>{if(!mem.get(id))mem.set(id,small(url));return mem.get(id)};
/* फोटो छोटी करके देता है */
export const shrink=f=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{const k=Math.min(1,800/Math.max(i.width,i.height)),c=document.createElement('canvas');c.width=i.width*k;c.height=i.height*k;c.getContext('2d').drawImage(i,0,0,c.width,c.height);URL.revokeObjectURL(i.src);ok(c.toDataURL('image/jpeg',.6))};i.onerror=no;i.src=URL.createObjectURL(f)});
