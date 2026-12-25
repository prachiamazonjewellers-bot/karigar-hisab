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
export async function savePic(id,url,t,sid){if(!store.demo)cloud?cloud.savePic(id,url,t,sid).catch(()=>store.onfail()):await tx('readwrite',s=>s.put({url,t},id));if(!mem.get(id))mem.set(id,small(url))}
/* मिल गई तो पता देता है, नहीं तो लाकर स्क्रीन ताज़ा करता है */
export function pic(id){if(!mem.has(id)){mem.set(id,'');(cloud&&!store.demo?cloud.getPic(id).then(url=>({url})):tx('readonly',s=>s.get(id))).then(r=>{if(r?.url){mem.set(id,small(r.url));dispatchEvent(new Event('data'))}}).catch(()=>{if(cloud)mem.delete(id)})}return mem.get(id)}
export function purge(){if(store.demo||cloud)return;const cut=Date.now()-DAYS*864e5;let n=0;
 for(const l of Object.values(store.DB.logs)){for(const k of ['a','z'])if(l[k]&&l[k].t<cut){mem.delete(l[k].id);delete l[k];n++}
  if(l.p&&new Date(l.date+'T12:00').getTime()<cut){delete l.p;n++}}
 if(n)store.save();
 tx('readwrite',s=>{const r=s.openCursor();r.onsuccess=()=>{const c=r.result;if(!c)return;if(c.value.t<cut)c.delete();c.continue()}}).catch(()=>{})}
/* फोटो का data: स्क्रीन पर न आई हो तो लाकर */
export const got=async id=>(mem.get(id)&&await whole(mem.get(id)))||(cloud&&!store.demo?await cloud.getPic(id):(await tx('readonly',s=>s.get(id)))?.url)||'';
export const hold=(id,url)=>{if(!mem.get(id))mem.set(id,small(url));return mem.get(id)};
/* फोटो छोटी करके देता है */
export const shrink=f=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{const k=Math.min(1,800/Math.max(i.width,i.height)),c=document.createElement('canvas');c.width=i.width*k;c.height=i.height*k;c.getContext('2d').drawImage(i,0,0,c.width,c.height);URL.revokeObjectURL(i.src);ok(c.toDataURL('image/jpeg',.6))};i.onerror=no;i.src=URL.createObjectURL(f)});
