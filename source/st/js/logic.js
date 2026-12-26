/* हिसाब-किताब: कौन सा काम किस दिन दिखे, कितना हुआ, और लिखी हुई लाइन को समझना */
import {store,uid,blank} from './store.js';
import {full,line} from './words.js';
const two=n=>n<10?'0'+n:''+n,fmt=d=>d.getFullYear()+'-'+two(d.getMonth()+1)+'-'+two(d.getDate());
export const day=n=>{const d=new Date();if(n)d.setDate(d.getDate()+n);return fmt(d)};
/* एक बार निकाला हुआ हिसाब तब तक याद रहता है जब तक data या तारीख न बदले: हर दबाव पर दोबारा नहीं गिनते */
const kept=new Map();let kr='';
export const once=(k,f)=>{const r=store.rev+'|'+store.demo+'|'+day(0);if(r!==kr){kept.clear();kr=r}if(!kept.has(k))kept.set(k,f());return kept.get(k)};
export const nice=d=>d===day(0)?'आज':d===day(1)?'कल':d===day(-1)?'बीता कल':d.split('-').reverse().join('/');
export const clock=ms=>{const d=new Date(ms),h=d.getHours();return (h%12||12)+':'+two(d.getMinutes())+(h<12?' am':' pm')};
export const ST={n:['शुरू नहीं करा',0],h:['थोड़ा करा है',50],b:['थोड़ा करा है',75],f:['कर दिया है',100]};
/* काम तीन तरह के: d = आज का, w = हफ्ते का (सोमवार से), m = महीने का। टिक उसी दिन/हफ्ते/महीने के लिए गिना जाता है। */
export const PER={d:['आज','आज के काम','रोज़ अपने आप'],w:['हफ्ता','हफ्ते के काम','हर हफ्ते अपने आप'],m:['महीना','महीने के काम','हर महीने अपने आप'],r:['रोज़','रोज़ के काम','रोज़ अपने आप']};
/* चार सेक्शन: r रोज़, d आज, w हफ्ता, m महीना */
export const sec=t=>per(t)==='d'&&t.rep?'r':per(t),SECS=['r','d','w','m'];
export const inSec=(s,k)=>list(s,k==='r'?'d':k).filter(t=>sec(t)===k);
/* काम देते समय सेक्शन लगाना। जिसमें पहले से हफ्ता, महीना, रोज़ या आगे की तारीख बोली या चुनी है उसे नहीं छेड़ते। */
export const said=x=>x.per!=='d'||!!x.rep||(x.date||day(0))>day(0);
export const per=t=>t.per||'d';
export const pkey=(p,d)=>{if(p==='m')return d.slice(0,7)+'-01';if(p!=='w')return d;const [y,m,g]=d.split('-').map(Number),x=new Date(y,m-1,g);x.setDate(x.getDate()-(x.getDay()+6)%7);return fmt(x)};
export const view={off:0};export const date=()=>day(view.off);
/* मैनेजर को भी मेंबर की तरह काम दिया जाता है, पर वो टीम की लिस्ट (staff) में नहीं गिना जाता */
export const MAN={id:'manager',name:'मैनेजर'};
export const staff=()=>store.cfg.staff,man=id=>id==='manager'?MAN:staff().find(s=>s.id===id);
export const kids=p=>store.cfg.depts.filter(d=>(d.p||'')===p),dep=id=>store.cfg.depts.find(d=>d.id===id);
export const works=id=>(store.cfg.tpl||[]).filter(x=>x.dept===id);
export const short=n=>n.includes(' — ')?n.split(' — ')[1]:n;
/* लाइन पढ़कर विभाग पहचानना: विभाग, उसके अंदर के नाम और वैरायटी, सबसे लंबा और सबसे अंदर वाला मेल जीतता है */
export const guess=x=>{const t=' '+nm(x).replace(/[^\p{L}\p{M}\p{N} ]/gu,' ').replace(/\s+/g,' ')+' ',deep=d=>{let n=0;while(d?.p){n++;d=dep(d.p)}return n};let b='',m=0;for(const d of store.cfg.depts)for(const w of [short(d.name),...(d.v||[])]){const k=nm(w);if(k.length<3||!t.includes(' '+k+' '))continue;const s=k.length*10+deep(d);if(s>m){m=s;b=d.id}}return b};
/* एक साँस में बोले कई काम अलग करना: "... करना है और ... करना है" */
export const cut=t=>t.split(/(?<=\s(?:है|हैं|करो|दो|देना))\s+(?:(?:और|फिर|उसके बाद|साथ में)\s+)?(?=\S+\s+\S+)/).map(x=>x.trim()).filter(Boolean);
export const called=t=>{const o=[];for(const w of nm(t).split(/\s+/))for(const s of [...staff(),MAN]){const f=nm(s.name.split(/\s+/)[0]);if((w===f||w===f+'को'||w===f+'जी')&&!o.includes(s.id))o.push(s.id)}return/(^|\s)(सबको|सभी)(\s|$)/.test(t)?staff().map(s=>s.id):o};
/* लिस्ट वाले काम का पूरा नाम। f = ओनर ने खुद जोड़ा: जैसा लिखा वैसा, आगे वो चीज़ जिसके अंदर है ("पायल पैकिंग: डिब्बा लगाना है") */
const verb=t=>/(ना|नी|ने|है|हैं|करो|दो|लो)$/.test(t.trim());
export const tt=(x,d=dep(x.dept))=>{if(!d)return x.title;if(!x.f)return line(short(d.name),x.title);const t=x.title.trim(),w=/(ना|नी)$/.test(t)?t+' है':t,a=[];let y=d;while(y?.p){a.unshift(short(y.name));y=dep(y.p)}const p=a.slice(-2).join(' ');return p&&!t.includes(p)?p+': '+w:w};
/* जो काम बाद में ग्रुप बन गया (उसके अंदर छोटे काम जुड़े), वो पूरा काम भी दिया जा सकता है */
export const whole=d=>d?.t&&dep(d.p)?tt({title:d.t,f:d.tf,dept:d.p}):'';
/* किसी चीज़ के अंदर नया जोड़ना: काम या वैरायटी हो तो पहले वो ग्रुप बनती है। ग्रुप की id लौटाता है। */
export function inside(kd,i,uid){const c=store.cfg;if(kd==='dep')return i;const id=uid();
 if(kd==='tpl'){const n=c.tpl.findIndex(x=>x.id===i),x=c.tpl[n];if(!x)return '';c.tpl.splice(n,1);c.depts.push({id,name:x.title,p:x.dept,...(verb(x.title)||!x.f?{t:x.title,...(x.f?{tf:1}:{})}:{})});return id}
 const [d,n]=i.split('|'),v=dep(d)?.v,name=v?.[+n];if(!name)return '';v.splice(+n,1);c.depts.push({id,name,p:d});return id}
export const path=id=>{const a=[];let x=dep(id);while(x){a.unshift(short(x.name));x=dep(x.p)}return a.join(' › ')};
/* gone = हटाया हुआ काम जिस पर कुछ हुआ था: लिस्ट में नहीं दिखता, पर हिसाब में गिना जाता है */
/* own = मेंबर ने अपने मन से किया काम। उसी के log में title के साथ रहता है। */
const owns=()=>once('owns',()=>{const m={};for(const [key,l] of Object.entries(store.DB.logs))if(l.own)m[l.tid]={id:l.tid,key,title:l.title||'अपना काम',dept:'',sids:[l.sid],pri:'n',per:'d',rep:false,date:l.date,due:'',st:{[l.sid]:l.s},redo:l.redo,gone:l.gone,own:true,fd:l.s==='f'&&l.ft?fmt(new Date(l.ft)):''};return m});
export const T=id=>store.DB.tasks[id]||owns()[id];
export const putT=(id,o)=>{const w=owns()[id];if(!w)return store.put('tasks',id,o);const {st,title,redo,gone}=o,p={};if(st)p.s=st[w.sids[0]]||'n';if('title'in o)p.title=title;if('redo'in o)p.redo=redo;if('gone'in o)p.gone=gone;if(Object.keys(p).length)store.put('logs',w.key,p)};
export const newOwn=(id,sid,o)=>store.put('logs',`${id}_${sid}_${day(0)}`,{tid:id,sid,date:day(0),own:1,s:'n',ms:Date.now(),...o});
const every=()=>once('every',()=>[...Object.entries(store.DB.tasks).map(([id,t])=>({...t,id})),...Object.values(owns())]);
export const tasks=()=>once('tasks',()=>every().filter(t=>!t.gone));
export const lid=(t,s)=>T(t)?.key||`${t}_${s}_${pkey(per(T(t)||{}),date())}`,log=(t,s)=>store.DB.logs[lid(t.id,s)]||{};
export const st=(t,s)=>log(t,s).s||(!t.rep&&t.st?.[s])||'n';
const vis=(t,s,d)=>t.sids.includes(s)&&(t.rep?pkey(per(t),d)>=pkey(per(t),t.date)&&(!t.end||d<=t.end):pkey(per(t),t.date)===pkey(per(t),d)||!!store.DB.logs[`${t.id}_${s}_${pkey(per(t),d)}`]?.s||t.fd===d||(d===day(0)&&t.date<d&&(t.st?.[s]||'n')!=='f'));
/* काम पर लिखे नोट। काम कई दिन चले तो हर दिन के log से, पुराने पहले। */
export const notesOf=(t,s)=>once('nt'+t+s,()=>{const x=T(t),k=x&&!x.rep&&!x.key?`${t}_${s}_`:'',L1=x?(k?Object.entries(store.DB.logs).filter(([i])=>i.startsWith(k)):[[lid(t,s),store.DB.logs[lid(t,s)]||{}]]):[],o=[];for(const [key,l] of L1)for(const [id,n] of Object.entries(l.nt||{}))if(n)o.push({...n,id,key});return o.sort((a,b)=>a.t-b.t)});
/* किसी दिन पूरे किए हुए काम, जिस दिन पूरे हुए उसी दिन में */
export const doneOn=(s,d)=>once('do'+s+d,()=>{const o=[];for(const [,l] of Object.entries(store.DB.logs)){if(l.sid!==s||l.s!=='f'||(l.ft?fmt(new Date(l.ft)):l.date)!==d)continue;const t=T(l.tid);if(t)o.push([l.ft||0,t.id?t:{...t,id:l.tid}])}return o.sort((a,b)=>b[0]-a[0]).map(x=>x[1])});
const byS=s=>once('by'+s,()=>tasks().filter(t=>t.sids.includes(s)));
export const list=(s,p)=>once('l'+s+(p||'')+view.off,()=>byS(s).filter(t=>(!p||per(t)===p)&&vis(t,s,date())).sort((a,b)=>(b.pri==='h')-(a.pri==='h')||(a.due||'9').localeCompare(b.due||'9')));
export const sts=(s,p)=>list(s,p).map(t=>st(t,s)),done=a=>a.filter(k=>k==='f').length;
export const score=s=>{const a=sts(s);return a.length?Math.round(a.reduce((n,k)=>n+ST[k][1],0)/a.length):0};
export const setSt=(t,s,k)=>{if(T(t).own){store.put('logs',lid(t,s),{s:k});return}store.put('logs',lid(t,s),{tid:t,sid:s,date:date(),s:k,...(k==='f'||k==='n'?{r:''}:{})});const X=store.DB.tasks[t];if(!X.rep&&!view.off)store.put("tasks",t,{st:{...X.st,[s]:k}})};
export const punches=s=>Object.entries(store.DB.att).filter(([,a])=>a.sid===s&&a.date===date()).map(([id,a])=>({...a,id})).sort((a,b)=>a.ms-b.ms);
export function hours(s){let t=0,i=null;for(const p of punches(s)){if(p.k==='i')i??=p.ms;else if(i){t+=p.ms-i;i=null}}return t/36e5}
/* नाम के साथ जी */
export const dn=s=>s?.id==='manager'?'मैनेजर':!s?'':/(^|\s)जी$/.test(s.name)||s.id==='owner'?s.name:s.name+' जी';

export const names=a=>a.length>1&&a.length===staff().length&&!a.includes('manager')?'सब':a.map(i=>dn(man(i))).filter(Boolean).join(', ');
export function report(r){let o=`*${r?'शाम की रिपोर्ट':'आज का काम'} – ${date().split('-').reverse().join('/')}*\n`;
 for(const s of [MAN,...staff()]){const L=list(s.id);if(!L.length)continue;o+=`\n*${dn(s)}*${r?` – ${score(s.id)}%`:''}\n`;
  L.forEach((t,i)=>{const n=log(t,s.id).r;o+=`${i+1}. ${t.pri==='h'?'*ज़रूरी* ':''}${t.title}${per(t)==='d'?'':per(t)==='w'?' [हफ्ते का]':' [महीने का]'}${r?' → '+ST[st(t,s.id)][0]+(n?` (${n})`:''):t.due?` (आखिरी ${nice(t.due)})`:''}\n`})}return o}

/* "राहुल और पूजा को झुमकी पैकिंग कल ज़रूरी, अमित को सफाई" → अलग-अलग काम */
const nmc=new Map();export const nm=s=>{let r=nmc.get(s);if(r===undefined){if(nmc.size>8000)nmc.clear();nmc.set(s,r=nm1(s))}return r};
const nm1=s=>s.normalize('NFD').replace(/\u093c/g,'').toLowerCase().replace(/[।.!?:]+$/,'');
const is=(w,...a)=>a.some(x=>nm(x)===w);
export const deptOf=x=>{const nt=' '+nm(x)+' ';return store.cfg.depts.filter(d=>d.p).map(d=>[d.id,nm(d.name)]).filter(([,n])=>nt.includes(' '+n+' ')).sort((a,b)=>nt.indexOf(a[1])-nt.indexOf(b[1])||b[1].length-a[1].length)[0]?.[0]||''};

/* किसी टीम का महीने का हिसाब: हर दिया हुआ काम, और बार-बार वाला काम हर दिन/हफ्ते/महीने अलग गिना जाता है */
export function hist(sid,ym){const out=[],T=day(0),[y,m]=ym.split('-').map(Number),end=new Date(y,m,0).getDate(),D=[...Array(end)].map((_,i)=>`${ym}-${String(i+1).padStart(2,'0')}`).filter(d=>d<=T);
 for(const t of every()){if(!t.sids.includes(sid))continue;const p=per(t),row=k=>{const l=store.DB.logs[`${t.id}_${sid}_${k}`];return{t,d:k,s:l?.s||'n',l:l||{}}};
  if(t.rep){for(const k of new Set(D.map(d=>pkey(p,d))))if(k.startsWith(ym)&&k>=pkey(p,t.date)&&(!t.end||k<=t.end)){const x=row(k);if(!t.gone||x.s==='f')out.push(x)}}
  else if(t.date.startsWith(ym)&&t.date<=T){const x=row(pkey(p,t.date));x.d=t.date;x.s=t.st?.[sid]||x.s;if(!t.gone||x.s==='f')out.push(x)}}
 return out.sort((a,b)=>b.d.localeCompare(a.d))}
export const came=(sid,ym)=>new Set(Object.values(store.DB.att).filter(a=>a.sid===sid&&a.k==='i'&&a.date.startsWith(ym)).map(a=>a.date)).size;
/* जाँच के लिए रुके काम */
export const waiting=()=>once('wait',()=>Object.entries(store.DB.logs).filter(([,l])=>l.c==='w'&&l.s==='f'&&T(l.tid)&&!T(l.tid).gone&&man(l.sid)).map(([key,l])=>({key,l,t:{...T(l.tid),id:l.tid},s:man(l.sid)})).sort((a,b)=>(a.l.ft||0)-(b.l.ft||0)));
/* काम को आज/हफ्ता/महीना में ले जाना, अब तक की प्रगति और फोटो साथ रहती हैं */
export function shift(id,p){const t=T(id);if(t.own||per(t)===p)return;const old=t.sids.map(s=>[s,st({...t,id},s),store.DB.logs[lid(id,s)]]);store.put('tasks',id,{per:p,...(t.rep?{}:{date:day(0)})});for(const [s,k,l] of old)if(l||k!=='n')store.put('logs',lid(id,s),{...l,tid:id,sid:s,date:date(),s:k})}

/* अपने आप सुझाव: पहले किसको, कौन सा काम, कितने दिन में दिया था, उसी से सीखता है। इसमें AI या internet नहीं लगता। */
const gap=(a,b)=>Math.round((new Date(b+'T12:00')-new Date(a+'T12:00'))/864e5);
export const skey=(title,sid)=>nm(title)+'|'+sid;
const now=s=>once('now'+s,()=>{const T=day(0);return new Set(byS(s).filter(t=>t.date>T||vis(t,s,T)).map(t=>nm(t.title)))});
export const given=(title,sid)=>now(sid).has(nm(title));
export const hidden=k=>(store.cfg.no?.[k]||'')>day(0);
/* माइक एक बात के कई अंदाज़े देता है: जिसमें टीम के नाम और दुकान के शब्द सबसे ज़्यादा हों वो लेते हैं */
const vocab=()=>once('voc',()=>{const s=new Set(),add=t=>{for(const w of nm(t).split(/[\s,()\/›—-]+/))if(w.length>1)s.add(w)};staff().forEach(x=>add(x.name));for(const d of store.cfg.depts){add(d.name);(d.v||[]).forEach(add)}(store.cfg.tpl||[]).forEach(t=>add(t.title));tasks().forEach(t=>add(t.title));return s});
export const best=A=>{const V=vocab(),N=new Set([MAN,...staff()].map(s=>nm(s.name.split(/\s+/)[0]))),sc=t=>nm(t).split(/\s+/).reduce((n,w)=>n+(N.has(w)?2:V.has(w)?1:0),0);let b=A[0]||'',m=sc(b);for(const t of A.slice(1)){const k=sc(t);if(k>m){m=k;b=t}}return b};
/* पुराने कामों की लिस्ट: जो अभी चल रहे हैं उन्हें छोड़कर, इसी मेंबर के पहले */
export const olds=sids=>once('old'+sids,()=>{const m=new Map();for(const t of tasks()){const k=nm(t.title),mine=t.sids.some(s=>sids.includes(s)),o=m.get(k);if(!o)m.set(k,{title:t.title,dept:t.dept||'',d:t.date,mine});else{o.mine||=mine;if(t.date>o.d)o.d=t.date}}
 return [...m.values()].filter(x=>!(sids.length&&sids.every(s=>given(x.title,s)))).sort((a,b)=>b.mine-a.mine||b.d.localeCompare(a.d)).slice(0,60)});
export const suggest=()=>once('sug',suggest1);
function suggest1(){const H={},T=day(0);
 for(const t of tasks())if(!t.rep)for(const s of t.sids)if(man(s))(H[skey(t.title,s)]??={t,s,d:new Set()}).d.add(t.date);
 const out={};for(const [k,{t,s,d}] of Object.entries(H)){const D=[...d].sort();if(D.length<2||hidden(k)||given(t.title,s))continue;
  const g=D.slice(1).map((x,i)=>gap(D[i],x)).sort((a,b)=>a-b),m=Math.max(1,g[g.length>>1]),n=gap(D.at(-1),T);if(n<m||n>m*3+7)continue;
  const o=out[nm(t.title)+per(t)]??={title:t.title,dept:t.dept,per:per(t),pri:t.pri,rep:false,sids:[],n:0,why:m===1?'लगभग रोज़ देते हो':`हर ${m} दिन में देते हो`};o.sids.push(s);o.n=Math.max(o.n,D.length)}
 return Object.values(out).sort((a,b)=>b.n-a.n).slice(0,8)}

/* दुकान की अपनी काम वाली लिस्ट से: जो बहुत दिन से किसी को नहीं दिया। रोज़ अलग-अलग विभाग से, उसी को जो ये विभाग करता है या जिसके पास काम कम है। */
export const idle=()=>once('idle',()=>{const T=day(0),last={},by={};for(const t of tasks()){const k=nm(t.title);if(!(last[k]>t.date))last[k]=t.date;for(const s of t.sids)if(s!=='manager'&&man(s)){const o=by[t.dept||'']??={};o[s]=(o[s]||0)+1}}
 if(!staff().length)return[];const live=new Set(tasks().filter(t=>t.rep||t.date>=T||(t.st&&t.sids.some(s=>(t.st[s]||'n')!=='f'))).map(t=>nm(t.title)));
 let h=0;for(const c of T)h=(h*31+c.charCodeAt(0))>>>0;const rnd=s=>{let x=h;for(const c of s)x=(x*33^c.charCodeAt(0))>>>0;return x};
 const P=(store.cfg.tpl||[]).map(x=>{const d=dep(x.dept);if(!d)return null;const title=tt(x,d),k=nm(title);if(live.has(k))return null;const g=last[k]?gap(last[k],T):0;if(last[k]&&g<6)return null;return{title,dept:x.dept,g,r:rnd(k)}}).filter(Boolean).sort((a,b)=>(b.g>0)-(a.g>0)||a.r-b.r);
 const used=new Set(),load=Object.fromEntries(staff().map(s=>[s.id,list(s.id,'d').length])),out=[];
 for(const x of P){let top=x.dept;while(dep(top)?.p)top=dep(top).p;if(used.has(top))continue;const o=Object.entries(by[x.dept]||{}).sort((a,b)=>b[1]-a[1])[0]?.[0],s=o||Object.entries(load).sort((a,b)=>a[1]-b[1])[0][0];if(hidden(skey(x.title,s)))continue;used.add(top);load[s]=(load[s]||0)+1;out.push({title:x.title,dept:x.dept,per:'d',pri:'n',rep:false,date:T,sids:[s],n:0,why:x.g?`${x.g} दिन से नहीं हुआ`:'काफी दिन से नहीं दिया'});if(out.length>=4)break}
 return out});

export function parse(txt,F){let last=[];return txt.split(/[\n,]+/).map(x=>x.trim()).filter(Boolean).map(line=>{
 const out=[];let sids=[],pri=F.pri,rep=F.rep,pr=F.per,d=F.date,who=false,low=false;
 line=line.normalize('NFD').replace(/(^|\s)(?:(हर|इस)\s+)?(हफ\u093c?्त[ेा]|महीन[ेा])(?:\s+(?:का|के|की|में|भर|तक))?(?=\s|$)/,(_,a,h,w)=>{pr=w[0]==='ह'?'w':'m';if(h==='हर')rep=true;return a});
 /* "कल का माल" में कल दिन नहीं, काम का हिस्सा है */
 const WS=line.trim().split(/\s+/);for(const [wi,raw] of WS.entries()){const k=nm(raw),of=is(nm(WS[wi+1]||''),'का','की','के','वाला','वाली','वाले');
  const s=[...staff(),MAN].find(s=>{const f=nm(s.name.split(/\s+/)[0]);return k===f||k===f+'को'||k===f+'जी'});
  if(s){if(!sids.includes(s.id))sids.push(s.id);who=true;continue}
  if(is(k,'सबको','सभी')){sids=staff().map(s=>s.id);who=true;continue}
  if(who&&(is(k,'को','और','से','जी')||staff().some(s=>sids.includes(s.id)&&s.name.split(/\s+/).slice(1).some(z=>nm(z)===k))))continue;
  who=false;
  if(is(k,'कम')&&/ज़रूरी|जरूरी/.test(line.normalize('NFC'))){low=true;continue}
  if(is(k,'ज़रूरी','अर्जेंट','urgent','jaruri','zaruri')){pri=low?'n':'h';continue}
  if(is(k,'रोज़','रोज़ाना','daily','roz')){rep=true;continue}
  if(of&&is(k,'आज','कल','परसों')){out.push(raw);continue}
  if(is(k,'आज','aaj')){d=day(0);continue}if(is(k,'कल','kal')){d=day(1);continue}if(is(k,'परसों')){d=day(2);continue}
  out.push(raw)}
 if(sids.length)last=sids;else sids=last.length?last:F.sids;
 const title=out.join(' ');
 const dp=deptOf(title);return{title:full(title.normalize('NFC'),(dep(dp)?.name||'').normalize('NFC')),dept:dp,sids,pri,rep,per:pr,date:pr==='d'?d:day(0),due:F.due}}).filter(x=>x.title)}

/* नमूना: सिर्फ देखने के लिए, सेव नहीं होता */
export function startDemo(){store.demo=true;store.DB=blank();const D=store.DB,T=day(0);D.config.main.ownerPin='1111';D.config.main.managerPin='2222';D.config.main.staff=['राहुल','पूजा','अमित'].map((name,i)=>({id:'s'+(i+1),name,pin:`${i+3}`.repeat(4)}));
 const g=n=>store.cfg.depts.find(d=>d.name===n)?.id||'';
 [['पायल गिनकर रजिस्टर में चढ़ानी है','पायल',['s1'],'h',1,{}],['पार्सल पैक करके कूरियर बुक करना है','डिस्पैच',['s1','s3'],'h',0,{s3:'b'}],['दुकान की सफाई करनी है','',['s1','s2','s3'],'n',1,{s1:'f',s2:'f',s3:'f'}],['झुमकी के नए माल की फोटो खींचनी है','झुमकी',['s2'],'n',0,{s2:'f'}],['ब्लैक माला को पैक करना है','ब्लैक माला',['s2'],'n',0,{s2:'h'}],['माइक्रो पेंडल पर रेट डालना है','माइक्रो पेंडल',['s1'],'n',0,{}],['पूरे सिल्वर स्टॉक की गिनती करनी है','',['s1','s2'],'h',1,{},'w'],['ट्रे और काउंटर की सफाई करनी है','',['s3'],'n',1,{},'w'],['जो माल कम है उसकी लिस्ट बनानी है','',['s1'],'h',1,{},'m'],['पुराना माल अलग करना है','',['s2','s3'],'n',1,{},'m']].forEach(([title,d,sids,pri,rep,s,per='d'],i)=>{
  D.tasks['t'+i]={title,dept:g(d),sids,pri,rep:!!rep,per,date:T,due:i===1?T:'',st:rep?{}:s};for(const k in s)D.logs[`t${i}_${k}_${T}`]={tid:'t'+i,sid:k,date:T,s:s[k],...(i===1?{r:'सामान खत्म'}:{})}});
 /* पिछले दिनों के काम, ताकि सुझाव दिखें */
 [[1,2,3],[2,4,6],[7,14]].forEach((a,i)=>a.forEach(n=>{const [title,d,sid]=[['पार्सल की आखिरी जाँच करनी है','पैकिंग','s2'],['नए माल की फोटो लेनी है','झुमकी','s3'],['सप्लायर को ऑर्डर बताना है','','s1']][i];D.tasks[`o${i}_${n}`]={title,dept:g(d),sids:[sid],pri:i?'n':'h',per:'d',rep:false,date:day(-n),due:'',st:{[sid]:'f'}}}));
 Object.assign(D.logs[`t3_s2_${T}`],{c:'w',ft:Date.now()-9e5});D.notes.x1={to:'boss',ms:Date.now()-9e5,m:'पूजा ने पूरा किया: झुमकी के नए माल की फोटो खींचनी है',go:'ck',rd:{}};D.tasks.t1.ph=true;
 ['s1','s2'].forEach((sid,i)=>{const ms=Date.now()-(i+1)*6e5;D.att['a'+i]={sid,date:T,k:'i',ms,t:clock(ms)}})}
