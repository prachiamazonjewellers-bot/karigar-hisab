/* AI सहायक: Claude से पूछता है (सिर्फ claude.ai के page पर)। न मिले तो logic.js का parse() और suggest() काम करते हैं। */
import {store} from './store.js';
import * as L from './logic.js';
export const AI={sample:null,dic:null};
const get=async n=>{try{return await window.claude?.use?.(n)||null}catch{return null}};
export function start(ready){get('sample').then(x=>{AI.sample=x;if(x)ready()});
 /* Chrome का माइक तुरंत तैयार; Claude वाला मिल जाए तो वो पहले */
 AI.dic=AI.chrome=own();if(AI.dic)ready();get('dictation').then(x=>{if(x){AI.dic=x;ready()}})}
/* Chrome का अपना माइक: website, file, या Chrome में खुला Claude page */
function own(){const R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R)return null;let r=null,fin=()=>{},par=()=>{},sta=()=>{};
 return{onFinal:f=>fin=f,onPartial:f=>par=f,onState:f=>sta=f,stop:async()=>r?.stop(),start:()=>new Promise((ok,no)=>{r=new R();r.lang='hi-IN';r.interimResults=true;r.maxAlternatives=5;let er;r.onstart=()=>{sta({state:'listening'});ok()};
  r.onresult=e=>{let live='';for(let i=e.resultIndex;i<e.results.length;i++){const R=e.results[i],t=R[0].transcript;if(R.isFinal)fin({text:L.best([...Array(R.length)].map((_,n)=>R[n].transcript))});else live+=t}if(live)par({text:live})};
  r.onerror=e=>{er=e.error;no({code:er})};r.onend=()=>sta({state:'idle',error:er});try{r.start()}catch{no({code:'aborted'})}})}}
const FORM='सिर्फ JSON array दो: [{"title":"काम पूरी सरल लाइन में, रोज़ की बोलचाल वाली हिंदी में, जैसे: पायल पर रेट डालना है, पायल को पैक करना है। नाम और दिन मत लिखो","staff":["लिस्ट वाला नाम"],"dept":"लिस्ट वाला सब-विभाग या खाली","per":"d|w|m","date":"YYYY-MM-DD","pri":"h|n","rep":true|false,"why":"5 शब्द में कारण"}]. date: किस दिन करना है (न बोला हो तो aaj). per: d=एक दिन का, w=हफ्ता, m=महीना. pri: h=ज़रूरी, n=कम ज़रूरी. rep: सिर्फ तब true जब बार-बार अपने आप आने को कहा हो.';
const facts=()=>JSON.stringify({aaj:L.day(0),vaar:new Date().toLocaleDateString('hi-IN',{weekday:'long'}),staff:L.staff().map(s=>s.name),vibhag:L.kids('').map(d=>({naam:L.short(d.name),sub:L.kids(d.id).map(x=>x.name)})),pichhle_kaam:[...L.tasks()].sort((a,b)=>b.date.localeCompare(a.date)).slice(0,70).map(t=>({kaam:t.title,kisko:L.names(t.sids),din:t.date,per:L.per(t),baar_baar:!!t.rep,pura:t.sids.every(s=>t.st?.[s]==='f')}))});
/* AI का जवाब जाँचकर ही लेते हैं: नाम और विभाग वही चलेंगे जो app में हैं */
function clean(a){if(!Array.isArray(a))return[];return a.slice(0,12).map(x=>{const title=String(x?.title||'').trim().slice(0,120),q=L.nm(String(x?.dept||''));
 return{title,sids:[...new Set((Array.isArray(x?.staff)?x.staff:[]).map(n=>L.staff().find(s=>L.nm(s.name)===L.nm(String(n)))?.id).filter(Boolean))],dept:L.deptOf(title)||(q&&store.cfg.depts.find(d=>d.p&&L.nm(d.name)===q)?.id)||'',per:['d','w','m'].includes(x?.per)?x.per:'d',pri:x?.pri==='n'?'n':'h',date:x?.per!=='w'&&x?.per!=='m'&&/^\d{4}-\d\d-\d\d$/.test(x?.date)&&x.date>=L.day(0)&&x.date<=L.day(60)?x.date:L.day(0),rep:x?.rep===true,why:String(x?.why||'').slice(0,60)}}).filter(x=>x.title)}
export const understand=async txt=>clean(await AI.sample.json(`तुम जूलरी की दुकान के काम बाँटने वाले सहायक हो। ओनर ने बोलकर ये कहा (बोली से लिखा है, शब्द गलत हो सकते हैं):\n"""${txt}"""\nइसे अलग-अलग कामों में बाँटो। नाम न बोला हो तो पिछले कामों से देखो कि ये काम कौन करता है और वही नाम दो; पक्का न हो तो staff खाली रखो। अपनी तरफ से नया काम मत जोड़ो।\nजानकारी: ${facts()}\n${FORM}`));
export const newIdeas=async()=>clean(await AI.sample.json(`तुम जूलरी की होलसेल दुकान के ओनर के सहायक हो। पिछले काम देखकर बताओ कि आज किसको क्या काम देना चाहिए: जो काम छूट रहे हैं, जिनका समय हो गया है, और 1-2 नए काम के काम। ज़्यादा से ज़्यादा 5। जो आज पहले से दिए हैं (din = aaj) या baar_baar वाले हैं उन्हें मत दोहराओ। हर काम में एक नाम दो।\nजानकारी: ${facts()}\n${FORM}`));
