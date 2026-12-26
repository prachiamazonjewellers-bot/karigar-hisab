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
const FORM='सिर्फ JSON array दो: [{"title":"काम पूरी सरल लाइन में, रोज़ की बोलचाल वाली हिंदी में, जैसे: पायल पर रेट डालना है, पायल को पैक करना है। नाम और दिन मत लिखो","staff":["लिस्ट वाला नाम"],"dept":"लिस्ट वाला सब-विभाग या खाली","per":"d|w|m","date":"YYYY-MM-DD","pri":"h|n","rep":true|false,"why":"5 शब्द में कारण"}]. date: किस दिन करना है (न बोला हो तो aaj). per: d=एक दिन का, w=हफ्ता, m=महीना. pri: n=कम ज़रूरी (आम तौर पर यही), h=ज़रूरी, सिर्फ तब जब ज़रूरी, अर्जेंट या जल्दी कहा हो. rep: सिर्फ तब true जब बार-बार अपने आप आने को कहा हो.';
/* बोली हुई बात और पुराने कामों में भी नाम की जगह M1, M2 */
const coded=t=>{let o=String(t);for(const [c,s] of who())for(const n of new Set([s.name,s.name.split(/\s+/)[0]]))if(n)o=o.split(/(\s+)/).map(w=>w.startsWith(n)&&w.length<=n.length+2?c+w.slice(n.length):w).join('');return o};
const facts=()=>JSON.stringify({aaj:L.day(0),vaar:new Date().toLocaleDateString('hi-IN',{weekday:'long'}),staff:who().map(x=>x[0]),vibhag:L.kids('').map(d=>({naam:L.short(d.name),andar:L.kids(d.id).map(x=>L.short(x.name)+(L.kids(x.id).length?' ('+L.kids(x.id).map(y=>L.short(y.name)).join(', ')+')':''))})),pichhle_kaam:[...L.tasks()].sort((a,b)=>b.date.localeCompare(a.date)).slice(0,70).map(t=>({kaam:coded(t.title),kisko:t.sids.map(i=>who().find(x=>x[1].id===i)?.[0]).filter(Boolean),din:t.date,per:L.per(t),baar_baar:!!t.rep,pura:t.sids.every(s=>t.st?.[s]==='f')}))});
/* AI का जवाब जाँचकर ही लेते हैं: नाम और विभाग वही चलेंगे जो app में हैं */
function clean(a){if(!Array.isArray(a))return[];return a.slice(0,12).map(x=>{const title=String(x?.title||'').trim().slice(0,120),q=L.nm(String(x?.dept||''));
 return{title,sids:[...new Set((Array.isArray(x?.staff)?x.staff:[]).map(n=>(who().find(x=>x[0]===String(n).trim().toUpperCase())?.[1]||L.staff().find(s=>L.nm(s.name)===L.nm(String(n))))?.id).filter(Boolean))],dept:(q&&store.cfg.depts.find(d=>L.nm(L.short(d.name))===q)?.id)||L.guess(title),per:['d','w','m'].includes(x?.per)?x.per:'d',pri:x?.pri==='h'?'h':'n',date:x?.per!=='w'&&x?.per!=='m'&&/^\d{4}-\d\d-\d\d$/.test(x?.date)&&x.date>=L.day(0)&&x.date<=L.day(60)?x.date:L.day(0),rep:x?.rep===true,why:String(x?.why||'').slice(0,60)}}).filter(x=>x.title)}
/* ओनर की अपनी चाबी वाली AI (Google Gemini)। नाम नहीं भेजते: मेंबर M1, M2 बनकर जाते हैं। */
const who=()=>[['MANAGER',L.MAN],...L.staff().map((s,i)=>['M'+(i+1),s])];
const G='https://generativelanguage.googleapis.com/v1beta/';let models=null,mk='';
const err=s=>new Error(s===400||s===401||s===403?'ये चाबी सही नहीं है, नई चाबी बनाकर डालो':s===429?'आज की फ्री सीमा पूरी हो गई, थोड़ी देर बाद':'AI से जवाब नहीं आया, थोड़ी देर बाद');
async function call(k,path,body){let r;try{r=await fetch(G+path,{method:body?'POST':'GET',headers:{'x-goog-api-key':k,...(body?{'Content-Type':'application/json'}:{})},...(body?{body:JSON.stringify(body)}:{})})}catch{throw new Error('Internet नहीं चल रहा')}if(!r.ok)throw Object.assign(err(r.status),{s:r.status});return r.json()}
/* सबसे नया flash अपने आप चुनते हैं, ताकि पुराना बंद हो तब भी चले */
async function pickModel(k){if(models&&mk===k)return models;const j=await call(k,'models?pageSize=200'),v=n=>+n.match(/gemini-(\d+(?:\.\d+)?)/)[1];
 models=(j.models||[]).filter(m=>/^models\/gemini-\d+(\.\d+)?-flash(-lite)?$/.test(m.name)&&m.supportedGenerationMethods?.includes('generateContent')).map(m=>m.name).sort((a,b)=>v(b)-v(a)||a.length-b.length).slice(0,5);mk=k;if(!models.length){models=null;throw new Error('इस चाबी में AI नहीं मिली')}return models}
async function gem(k,q){let last;for(const m of await pickModel(k))try{const j=await call(k,m+':generateContent',{contents:[{role:'user',parts:[{text:q}]}],generationConfig:{responseMimeType:'application/json'}});const t=(j.candidates?.[0]?.content?.parts||[]).filter(p=>!p.thought).map(p=>p.text||'').join('');return JSON.parse(t.replace(/^```(?:json)?|```$/gm,'').trim())}catch(e){last=e;if(e.s===400||e.s===401)throw e}throw last?.s||!last?.name?.includes('Syntax')?last:new Error('AI का जवाब समझ नहीं आया, फिर कोशिश करो')}
export const smart=()=>!!(AI.sample||store.cfg.gk);
export const tryKey=async k=>{models=null;await gem(k,'सिर्फ ये JSON दो: ["ok"]')};
const ask=q=>store.cfg.gk?gem(store.cfg.gk,q):AI.sample.json(q);
export const understand=async txt=>clean(await ask(`तुम जूलरी की दुकान के काम बाँटने वाले सहायक हो। ओनर ने बोलकर ये कहा (बोली से लिखा है, शब्द गलत हो सकते हैं):\n"""${coded(txt)}"""\nइसे अलग-अलग कामों में बाँटो, हर विभाग या चीज़ का काम अलग। नाम न बोला हो तो पिछले कामों से देखो कि ये काम कौन करता है और वही नाम दो; पक्का न हो तो staff खाली रखो। अपनी तरफ से नया काम मत जोड़ो।\nजानकारी: ${facts()}\n${FORM}`));
export const newIdeas=async()=>clean(await ask(`तुम जूलरी की होलसेल दुकान के ओनर के सहायक हो। पिछले काम देखकर बताओ कि आज किसको क्या काम देना चाहिए: जो काम छूट रहे हैं, जिनका समय हो गया है, और 1-2 नए काम के काम। त्योहार, शादी का सीज़न, महीने का दिन और हफ्ते का दिन भी ध्यान में रखो। ज़्यादा से ज़्यादा 5। जो आज पहले से दिए हैं (din = aaj) या baar_baar वाले हैं उन्हें मत दोहराओ। हर काम में एक नाम दो।\nजानकारी: ${facts()}\n${FORM}`));
