/* डेटा यहीं से पढ़ा और लिखा जाता है। अभी इसी फ़ोन के ब्राउज़र में रहता है।
   Firebase जोड़ते समय सिर्फ यही फ़ाइल बदलनी है: put, del और save। */
import {MASTER} from './master.js';
import {old} from './words.js';
import {cloud} from './cloud.js';
const KEY='prachi-staff-tasks-v1';
export const read=k=>{try{return JSON.parse(localStorage.getItem(k))}catch{return null}};
export const write=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v));return true}catch{return false}};
let n=0;export const uid=()=>'n'+Date.now().toString(36)+(++n);
export function master(){const depts=[],tpl=[];
 for(const [name,subs,def] of MASTER()){const p=uid();depts.push({id:p,name,p:''});
  for(const [sn,v,t] of subs){const c=uid();depts.push({id:c,name:sn,p,v:v||[]});for(const title of t||def)tpl.push({id:uid(),dept:c,title})}}
 return{depts,tpl}}
export const blank=()=>({config:{main:{ownerPin:null,staff:[],...master()}},tasks:{},logs:{},att:{},notes:{}});
/* पाँच तालिकाएँ: config (PIN, स्टाफ, विभाग), tasks (काम), logs (किसने कब कितना किया), att (हाज़िरी), notes (नोटिफिकेशन)। Firebase में यही पाँच collection बनेंगे। */
const load=()=>{const d=read(KEY)||blank();d.notes??={};for(const t of Object.values(d.tasks))t.title=old(t.title);return d};
const MAPS={st:1,redo:1,rd:1};let rec=null;
export const store={rev:0,DB:cloud?blank():load(),demo:false,onfail(){},blank,
 get cfg(){return this.DB.config.main},
 save(){this.rev++;if(this.demo)return true;if(cloud){cloud.flush();return true}if(write(KEY,this.DB))return true;this.onfail();return false},
 put(c,id,o){const old=this.DB[c][id];rec?.push([c,id,old,o]);this.DB[c][id]={...old,...o};if(!this.save()){if(old)this.DB[c][id]=old;else delete this.DB[c][id]}},
 del(c,id){rec?.push([c,id,this.DB[c][id],null]);delete this.DB[c][id];this.save()},
 /* fn चलाकर उसे वापस लेने वाला function देता है। वापसी में सिर्फ वही खाने लौटते हैं जो fn ने बदले, बीच में दूसरों का किया काम नहीं मिटता। */
 tx(fn){const was=this.DB,cfg=JSON.stringify(this.cfg),R=rec=[];try{fn()}finally{rec=null}
  if(this.DB!==was)return()=>{this.DB=was;this.save()};
  const C=JSON.parse(cfg),K=Object.keys({...C,...this.cfg}).filter(k=>JSON.stringify(C[k])!==JSON.stringify(this.cfg[k]));
  return()=>{const D=this.DB;for(const [c,id,old,o] of R.reverse()){const cur=D[c][id];if(!old){delete D[c][id];continue}if(!o||!cur){D[c][id]=old;continue}
    const n={...cur};for(const k in o){if(MAPS[k]&&o[k]&&cur[k]){const m={...cur[k]},w=old[k]||{};for(const s of new Set([...Object.keys(o[k]),...Object.keys(w)]))if(o[k][s]!==w[s]){if(w[s]===undefined)delete m[s];else m[s]=w[s]}n[k]=m}else if(old[k]===undefined)delete n[k];else n[k]=old[k]}/* टीम ओनर वाला निशान (दोबारा करो) खुद नहीं लगा सकती */if(c==='logs'&&n.c==='n'&&cloud?.role==='team')n.c='';D[c][id]=n}
   for(const k of K)if(C[k]===undefined)delete this.cfg[k];else this.cfg[k]=C[k];this.save()}},
 reload(){this.rev++;this.demo=false;this.DB=cloud?blank():load()}};
if(!cloud)addEventListener('storage',e=>{if(e.key===KEY&&!store.demo){store.reload();dispatchEvent(new Event('data'))}});
