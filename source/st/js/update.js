/* अपडेट बटन: सिर्फ अपने link वाली app में (__appv वहीं होता है)। नया रूप GitHub से लाकर phone में रखता है, फिर app दोबारा खुलती है। */
const G=window.__SRC||'https://raw.githubusercontent.com/prachiamazonjewellers-bot/karigar-hisab/staff-app/release/';
export const upd={on:()=>!!window.__appv,st:'',msg:''};
const ping=()=>dispatchEvent(new Event('data'));
const get=async(u,ms,headers)=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),ms);try{const r=await fetch(u,{cache:'no-store',signal:c.signal,headers});if(!r.ok)throw r.status;return await r.text()}finally{clearTimeout(t)}};
/* raw वाला पता 5 मिनट पुरानी बात बता सकता है, api वाला ताज़ा बताता है। दोनों से पूछकर जो नया हो वो लो। */
const API=window.__API||'https://api.github.com/repos/prachiamazonjewellers-bot/karigar-hisab/contents/release/version.json?ref=staff-app';
const info=async(fresh)=>{const q=[get(G+'version.json?t='+Date.now(),12000)];if(fresh)q.push(get(API+'&t='+Date.now(),8000,{Accept:'application/vnd.github.raw+json'}));
  const r=(await Promise.allSettled(q)).flatMap(x=>{try{const i=JSON.parse(x.value);return i.v&&i.file?[i]:[]}catch{return []}}).sort((a,b)=>a.v<b.v?1:-1);if(!r.length)throw 0;return r[0]};
/* 20261225103359 (UTC) → 25/12, 4:03 pm */
export const when=(v=window.__appv)=>{const m=/^(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)/.exec(v||'');if(!m)return '';const d=new Date(Date.UTC(m[1],m[2]-1,m[3],m[4],m[5])),h=d.getHours();return `${d.getDate()}/${d.getMonth()+1}, ${h%12||12}:${String(d.getMinutes()).padStart(2,'0')} ${h<12?'am':'pm'}`};
export async function look(){if(!upd.on()||upd.st==='run')return;try{const i=await info();if(upd.st!=='run'){upd.st=i.v>window.__appv?'new':'ok';ping()}}catch{}}
/* 'same' = पहले से नई, 'net' = नहीं आया, 'done' = लग गया */
export async function run(){if(upd.st==='run')return '';upd.st='run';ping();try{const i=await info(true);if(i.v<=window.__appv){upd.st='ok';return 'same'}
  const h=await get(G+i.file,60000),b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(h));if([...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')!==i.sha256)throw 0;
  await (await caches.open('prachi-app')).put('/_app',new Response(h,{headers:{'x-v':i.v}}));return 'done'}catch{upd.st='';return 'net'}}
