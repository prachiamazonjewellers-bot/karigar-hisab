/* शुरुआत यहाँ से: बटन, सरकाना, और स्क्रीन को ताज़ा करना */
import {store,write,uid,master} from './store.js';
import * as L from './logic.js';
import {cloud} from './cloud.js';
import {when as ver,upd,look,run as fetchNew} from './update.js';
import {vib,S,crew,doer,waits,fresh,draft,screen,sheet,sendBox,esc,role,can,box,on,unread,ideas} from './ui.js';
import {savePic,purge,shrink,got,wipe,hold as keep} from './photos.js';
import {AI,start,understand,newIdeas,smart,tryKey} from './ai.js';
const $=i=>document.getElementById(i),ME='prachi-staff-me',{day,staff,man,dep,kids,view}=L;

/* सिर्फ बदला हुआ हिस्सा बदलता है, पूरी स्क्रीन दोबारा नहीं बनती: इसलिए पुराने फ़ोन पर भी हल्का चलता है */
function morph(a,b){if(a.nodeType!==b.nodeType||a.nodeName!==b.nodeName||a.dataset?.key!==b.dataset?.key){a.replaceWith(b);return}
 if(a.nodeType!==1){if(a.nodeValue!==b.nodeValue)a.nodeValue=b.nodeValue;return}
 for(const x of [...a.attributes])if(!b.hasAttribute(x.name))a.removeAttribute(x.name);
 for(const x of b.attributes)if(a.getAttribute(x.name)!==x.value)a.setAttribute(x.name,x.value);
 kidsOf(a,b);if(a.hasAttribute('data-ctl')&&a.value!==(b.getAttribute('value')||''))a.value=b.getAttribute('value')||''}
function kidsOf(a,b){const A=[...a.childNodes],B=[...b.childNodes];B.forEach((n,i)=>A[i]?morph(A[i],n):a.append(n));A.slice(B.length).forEach(n=>n.remove())}
/* जो नहीं बदला उसे छूते भी नहीं; सिर्फ लिखने वाले खाने सही रखते हैं */
function paint(el,html){if(el._h===html){for(const i of el.querySelectorAll('[data-ctl]')){const v=i.getAttribute('value')||'';if(i.value!==v)i.value=v}return}el._h=html;if(el.id==='send')$('root')._h='';const t=document.createElement('template');t.innerHTML=html;kidsOf(el,t.content)}
/* नोटिफिकेशन: to = 'boss' (ओनर और मैनेजर) या टीम की id */
/* k = किस तरह की खबर। सेटिंग में बंद हो तो phone पर नहीं जाती, app की घंटी वाली लिस्ट में फिर भी रहती है। */
const note=(to,m,g,t,k)=>{store.put('notes',uid(),{to,m,go:g,ms:Date.now(),rd:{},by:S.me});if(on('nall')&&(!k||on(k))&&cloud&&!store.demo&&cloud.push.ready){const x=[to,t||'प्राची टास्क',m,uid()];Q.push(x);went.push(x);clearTimeout(qt);qt=setTimeout(fire,30)}};
/* phone वाला notification उसी पल जाता है */
let Q=[],went=[],qt;const fire=()=>{const X=Q;Q=[];clearTimeout(qt);for(const x of X)cloud.push.send(...x).catch(e=>console.warn('push',e?.code||e))};
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(Q.length)fire()}else cloud?.push.warm?.()});
const told=D=>{const by={};for(const x of D)for(const s of x.sids)(by[s]??=[]).push(x);for(const s in by)note(s,by[s].length>1?`${by[s].length} नए काम मिले`:'नया काम: '+by[s][0].title,'h',0,'ng')};
/* टिक लगाना: टीम पूरा करे तो जाँच में जाता है और ओनर को खबर */
const boss=s=>s==='manager'?'owner':'boss';
const finish=(t,s,k)=>{const team=doer(s),T=L.T(t);L.setSt(t,s,k);store.put('logs',L.lid(t,s),{c:k==='f'&&team&&on('check')?'w':'',ft:k==='f'?Date.now():0});
 if(k==='f'){if(T.redo?.[s]){const r={...T.redo};delete r[s];L.putT(t,{redo:r})}if(team)note(boss(s),`${L.dn(man(s))} ने पूरा किया: ${T.title}`,on('check')?'ck':'h',0,'nd')}};
const inside=id=>cloud&&!store.demo?!!cloud.role&&(cloud.role!=='team'||!!man(id)):id==='owner'?!!store.cfg.ownerPin:id==='manager'?!!store.cfg.managerPin||S.base==='owner':!!man(id);
/* Phone का back button: हर पेज की एक सीढ़ी। back दबाओ तो एक सीढ़ी पीछे, सबसे नीचे पहुँचो तो पूछता है। */
try{S.so=localStorage.getItem('prachi-so')||'p'}catch{S.so='p'}
const H={st:[{k:''},...Array.from({length:history.state?.i||0},()=>({k:'pin'}))],skip:0,ask:null,busy:false,bar:false,y:0},HOME='h||||#';
const place=()=>{if(!S.me)return 'pin';const x=S.sheet,F=S.F||{};return [S.tab,S.tab==='p'?S.open:S.tab==='h'&&S.per!=='d'?S.per:'',S.tab==='tr'||S.tab==='dl'?S.lv:S.tab==='h'?S.hw||'':'',S.tab==='add'?F.mode+'/'+(F.dp||[]).join():'',S.tab==='hs'?S.hs||'':''].join('|')+'#'+(x?[x.k,x.id||'',x.t||'',x.s||''].join('|'):'')+(S.pk?'#pk':'')+(S.sure?'#sure':'')};
const shot=()=>({tab:S.tab,open:S.open,per:S.per,lv:S.lv,hw:S.hw||'',hs:S.hs,sheet:S.sheet&&!['own','snap','ai','tri'].includes(S.sheet.k)?{...S.sheet}:null,F:S.F?{mode:S.F.mode,dp:S.F.dp,from:S.F.from}:null,y:0});
const home0=()=>({k:HOME,v:{tab:'h',open:'',per:'d',lv:'',hw:'',hs:S.hs,sheet:null,F:null,y:0}}),here1=()=>({k:place(),v:shot()});
const step=x=>{H.st.push(x);history.pushState({i:H.st.length-1},'')},jump=d=>{if(d){H.skip++;history.go(d)}};
/* पहली बार छूते ही नीचे की सीढ़ी लगती है (Chrome बिना छुए लगी सीढ़ी को नहीं मानता) */
const seed=()=>{if(H.st.length>1||H.ask||H.skip)return;if(S.me&&place()!==HOME)step(home0());step(here1())};
function track(){const n=H.st.length-1;if(H.busy||H.ask||H.skip||!n)return;const k=place(),cur=H.st[n],bar=H.bar,x=here1(),deep=q=>!q.endsWith('#');
 if(k===cur.k){cur.v={...x.v,y:cur.v?.y||0};return}
 if(cur.v)cur.v.y=H.y;
 if(k==='pin'||cur.k==='pin'){if(n>1){H.st=[H.st[0],{k:'pin'}];return jump(1-n)}if(k==='pin'||k===HOME)H.st[1]=x;else{H.st[1]=home0();step(x)}return}
 const j=H.st.findIndex((q,i)=>i&&i<n&&q.k===k);if(j>0){H.st.length=j+1;H.st[j]=x;return jump(j-n)}
 if(bar&&!deep(k)){if(k===HOME){H.st=[H.st[0],x];return jump(1-n)}H.st=[H.st[0],home0()];if(n===1)return step(x);H.st.push(x);return jump(2-n)}
 if(deep(cur.k)&&(!deep(k)||cur.k.includes('#tri'))){H.st[n]=x;return}
 step(x)}
addEventListener('popstate',e=>{if(H.skip){H.skip--;return track()}const i=e.state?.i||0,n=H.st.length-1;if(H.ask)return;if(i>n){H.skip++;return history.go(n-i)}
 if(!i){H.st.length=1;return askExit()}
 const was=place(),x=H.st[i];H.busy=true;try{if(S.mic||S.hold)AI.dic?.stop().catch(()=>{});if(S.me){S.pk=null;if(S.sure)S.sure=null;else if(S.sheet)A.close();H.st.length=i+1;if(x.v&&x.k!=='pin'){const {y,F,...v}=x.v;Object.assign(S,v,{sheet:v.sheet&&{...v.sheet},sure:null});if(F&&S.F)Object.assign(S.F,F)}}else H.st.length=i+1;draw()}finally{H.busy=false}
 x.k=place();if(x.k===was)return history.back();scrollTo(0,x.v?.y||0)});
function askExit(){const d=document.createElement('div');d.id='exit';d.className='sure';d.innerHTML='<div class="sbox" role="alertdialog" aria-label="App बंद करनी है?"><h2>App बंद करनी है?</h2><p>'+(cloud?.left?'रुको, कुछ काम अभी भेजना बाकी है। Internet आने दो।':'लॉगआउट नहीं होगा, अगली बार सीधी खुलेगी।')+'</p><button class="p f" data-x="y">हाँ, बंद करो</button><button class="s f" data-x="n">नहीं, चालू रखो</button></div>';
 d.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('[data-x]');if(b?.dataset.x==='y'){stay();window.close();setTimeout(()=>{const p=d.querySelector('p');if(p)p.textContent='अब back एक बार और दबाओ, app बंद हो जाएगी।'},250);return}if(b||e.target===d){d.remove();H.ask=null;seed()}});document.body.append(d);H.ask=d}
for(const t of ['pointerup','keydown','click'])document.addEventListener(t,e=>{H.y=scrollY;seed()},true);
addEventListener('online',()=>{if(S.link==='net')connect()});
function draw(){try{return paintAll()}finally{track()}}
function paintAll(){if(S.me&&!inside(S.me))S.me=null;paint($('root'),screen());const d=$('dlg');paint($('dc'),sheet());
 /* showModal नहीं: ताकि शीट खुली हो तब भी नीचे के बटन दबें */
 if(S.sn)eye();
 d.className=S.sheet?.k==='tri'?'tri':'';if(S.sheet&&!d.open){d.show();d.scrollTop=0}else if(!S.sheet&&d.open)d.close();
 $('veil').hidden=!S.sheet;document.documentElement.classList.toggle('lock',!!S.sheet);
 if(!S.me&&document.activeElement?.id!=='pin')$('pin')?.focus({preventScroll:true})}
const go=()=>{draw();scrollTo(0,0);document.querySelector('.tabs [aria-pressed=true]')?.scrollIntoView({inline:'center',block:'nearest'})};

const hap=n=>{if(vib.on)try{navigator.vibrate?.(n)}catch{}};
let undoFn=null,tm;
function toast(m,undo){undoFn=undo||null;$('toast').innerHTML=`<span class="gx">${esc(m)}</span>${undo?'<button class="s" data-a="undo">वापस लो</button>':'<span></span>'}`;$('toast').hidden=false;clearTimeout(tm);tm=setTimeout(()=>{$('toast').hidden=true},undo?3500:1800)}
const undoable=(m,fn)=>{went=[];const u=store.tx(fn),W=went;toast(m,()=>{u();calledOff(W)})};
/* notification तुरंत जाती है। "वापस लो" दबाया तो उसी की जगह "वापस ले लिया" दिखता है। */
const calledOff=W=>{if(!cloud||store.demo||!cloud.push.ready)return;for(const [to,t,m,g] of W)cloud.push.send(to,t,'वापस ले लिया: '+m,g).catch(()=>{})};
store.onfail=e=>toast(e?.code==='offline'?'Internet नहीं है। App बंद मत करना, internet आते ही चला जाएगा':cloud?'सेव नहीं हुआ। Internet देखो और फिर करो':'सेव नहीं हुआ। फ़ोन में जगह देखो, या app को Chrome में खोलो');

write(ME,null);
const enter=id=>{Object.assign(S,{sug:false,dn:false,sure:null,me:id,tab:'h',hw:'',pk:null,per:'d',open:'',pin:'',first:'',setup:'',sheet:null,F:fresh()});view.off=0;miss=0;daily()};
/* एक PIN = एक ही आदमी। इसी से पैनल पहचाना जाता है। */
const whose=p=>[...(store.cfg.ownerPin===p?['owner']:[]),...(store.cfg.managerPin===p?['manager']:[]),...staff().filter(s=>s.pin===p).map(s=>s.id)];
const taken=(p,me)=>whose(p).some(x=>x!==me);
let miss=0,until=0;
/* Firebase से बात होने तक "खुल रहा है" दिखता है */
const WHY={pin:'PIN गलत है, फिर से डालो',many:'बहुत बार गलत PIN। थोड़ी देर बाद डालो',net:'Internet नहीं चल रहा, फिर से डालो'};
async function online(f){if(S.wait)return;S.wait=true;S.pin='';draw();try{const id=await f();S.wait=false;S.base=id==='owner'||id==='manager'?id:'team';enter(id);go()}catch(e){console.warn(e);S.wait=false;S.pin='';toast(WHY[e?.code]||WHY.net);draw()}}
/* 30 मिनट के अंदर लौटे तो वही पेज खुलता है, बाद में होम */
const HERE='prachi-here',here=()=>{try{const x=JSON.parse(localStorage.getItem(HERE));return x&&Date.now()-x.t<30*6e4?x:null}catch{return null}};
const stay=()=>{try{S.me&&!store.demo?localStorage.setItem(HERE,JSON.stringify({t:Date.now(),me:S.me,tab:S.tab,per:S.per,open:S.open})):0}catch{}};
addEventListener('pagehide',stay);document.addEventListener('visibilitychange',()=>{if(document.hidden)stay()});setInterval(()=>{if(S.me&&!document.hidden)stay()},20000);
const back=x=>{if(['h','p','tm','dl','at','ck','dn','hs','sg','bx'].includes(x.tab))Object.assign(S,{tab:x.tab,per:x.per||'d',open:x.open||''});if(S.tab==='sg')load()};
async function connect(){S.link='wait';draw();try{S.link=await cloud.start(store);if(S.link==='new')store.cfg.ownerPin=null;
  if(S.link==='ready'){const x=here();S.wait=true;draw();let id=null;try{id=await cloud.resume()}catch(e){console.warn(e);if(cloud.signed)S.link='net'}S.wait=false;if(id){S.base=id==='owner'||id==='manager'?id:'team';enter(id);if(id===x?.me)back(x)}}}catch(e){console.warn(e);S.wait=false;S.link='net'}draw()}
function typed(v){if(S.wait)return;S.pin=v.replace(/\D/g,'').slice(0,4);if(S.pin.length<4)return;const p=S.pin,c=store.cfg;S.pin='';if(Date.now()<until)return toast('थोड़ा रुको, फिर डालो');
 if(S.setup||!c.ownerPin){if(!S.first){if(S.setup==='m'&&taken(p,'manager'))return toast('ये PIN ओनर का है, दूसरा डालो');S.first=p;return}if(p!==S.first){S.first='';return toast('दोनों PIN अलग थे, फिर से बनाओ')}
  S.first='';if(!c.ownerPin){c.ownerPin=p;store.save();S.setup='m';return}if(cloud&&!store.demo){online(()=>cloud.create(c.ownerPin,p));return}c.managerPin=p;store.save();S.base='owner';return enter('owner')}
 if(cloud&&!store.demo){online(()=>cloud.login(p));return}
 const w=whose(p)[0];if(w){S.base=w==='owner'||w==='manager'?w:'team';return enter(w)}if(++miss>=5){miss=0;until=Date.now()+30000;return toast('5 बार गलत PIN। 30 सेकंड बाद डालो')}toast('PIN गलत है, फिर से डालो')}
async function copy(t,ok='कॉपी हो गया, WhatsApp में पेस्ट करो'){try{await navigator.clipboard.writeText(t)}catch{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();const done=document.execCommand('copy');a.remove();if(!done)return void toast('कॉपी नहीं हुआ')}toast(ok);return true}
/* ---------- AI सहायक ---------- */
const load=()=>{S.G=ideas().map(x=>({...x,on:false}));S.pick=-1};
/* माइक की शीट खुली हो तो उसकी लिस्ट, नहीं तो सुझाव वाले पेज की */
const boxing=()=>S.sheet?.k==='ai'||S.tab==='bx',cur=()=>boxing()?box():S.G;
const toBox=P=>{const N=P.map(x=>({id:uid(),by:S.me,title:x.title,dept:x.dept||'',sids:x.sids,pri:x.pri,per:x.per,rep:!!x.rep,date:x.date||day(0),on:x.sids.length>0,...(x.ph?{ph:true}:{}),...(x.pic0?{pic0:x.pic0,pt:x.pt}:{}),...(x.e?{e:1}:{})}));store.cfg.box=[...(store.cfg.box||[]),...N];store.save();return N.map(x=>x.id)};
const unbox=ids=>{store.cfg.box=(store.cfg.box||[]).filter(x=>!ids.includes(x.id));store.save()};
const failed=e=>{if(store.cfg.gk&&!e?.code&&e?.message)return e.message;if(e?.code==='not_granted'){store.cfg.ai=false;store.save();return'AI की इजाज़त नहीं मिली'}return e?.code==='rate_limited'?'AI अभी व्यस्त है, थोड़ी देर बाद':'AI से जवाब नहीं आया'};
/* समझे हुए काम इसी मेंबर की लिस्ट में; जिसमें किसी और का नाम बोला वो जमा काम में */
function toCart(Q,e){const F=S.F,other=[];if(!F.sids.length&&!F.cart.length&&Q[0]?.sids.length)F.sids=[...Q[0].sids];for(const x of Q){if(x.sids.length&&x.sids.some(s=>!F.sids.includes(s))){other.push(e?{...x,e:1}:x);continue}if(F.cart.some(c=>c.title===x.title))continue;const own={};for(const k of ['per','pri','rep'])if(x[k]!==F[k])own[k]=x[k];if(x.date!==F.date||own.per)own.date=x.date;F.cart.push({title:x.title,dept:x.dept,...(e?{e:1}:{}),...(Object.keys(own).length?{own}:{})})}
 if(other.length){toBox(other);toast('दूसरे नाम वाला काम "जमा काम" में रख दिया')}}
const lof=l=>l==='box'?box():S.F.cart;
/* सुधार पक्का: जो लिखा वही रहता है। लाइन में किसी का नाम हो तो वो पहचानकर अलग कर देता है। */
function settle(l,x){if(!x.e)return;delete x.e;x.title=x.title.replace(/\s+/g,' ').trim();if(!x.title)return;const Q=L.parse(x.title.replace(/,/g,' '),{sids:[],pri:'n',rep:false,per:'d',date:day(0),due:''})[0];if(l==='box'&&Q?.sids.length){x.title=Q.title;x.sids=Q.sids;x.on=true}x.dept=L.deptOf(x.title)||x.dept||''}
function settleAll(l){const A=lof(l);if(!A.some(x=>x.e))return;for(const x of A)settle(l,x);if(l==='box'){store.cfg.box=(store.cfg.box||[]).filter(x=>x.title);store.save()}else S.F.cart=S.F.cart.filter(x=>x.title)}
let asking=0;
/* बोला हुआ तुरंत जुड़ता है (होम से: जमा काम में, मेंबर के पेज से: उसी के चुने कामों में)। AI हो तो बाद में लाइन सुधारता है। */
/* टीम का अपना काम: माइक से बोला या कैमरे से खींचा */
/* काम पर नोट: लड़का लिखे तो ओनर को, ओनर या मैनेजर लिखे तो लड़के को */
function saveNote(){const x=S.sheet,m=S.nx.replace(/\s+/g,' ').trim().slice(0,400),T=L.T(x.t);S.sheet=null;S.nx='';if(!m||!T)return;const who=x.all?T.sids.filter(man):[x.s],me=S.me;
 undoable('नोट सेव हो गया',()=>{for(const s of who){const key=L.lid(x.t,s),l=store.DB.logs[key],n={[uid()]:{w:me,m,t:Date.now()}};store.put('logs',key,l?{nt:{...(l.nt||{}),...n}}:{tid:x.t,sid:s,date:L.date(),s:L.st({...T,id:x.t},s),nt:n});if(doer(s))note(boss(s),`${L.dn(man(s))} का नोट: ${m} (${T.title})`,'h',0,'nb');else note(s,`नोट: ${m} (${T.title})`,'h',0,'nn')}})}
const openOwn=()=>{if(S.sheet?.k!=='own'){S.ow={title:'',a:null,z:null};S.sheet={k:'own'}}};
function saveOwn(k){const o=S.ow,t=o.title.replace(/\s+/g,' ').trim();if(!t&&!o.a&&!o.z){toast('काम बोलो, लिखो या फोटो खींचो');return}const id=uid(),me=S.me;S.sheet=null;S.ow=null;S.tab='h';S.per='d';view.off=0;
 undoable(k==='f'?'शाबाश! काम कर दिया':'जुड़ गया, पूरा हो तो टिक करना',()=>{L.newOwn(id,me,{title:t||'अपना काम',...(o.a?{a:o.a}:{}),...(o.z?{z:o.z}:{})});if(k==='f')finish(id,me,'f');else note('boss',`${L.dn(man(me))} अपने मन से कर रहे हैं: ${t||'अपना काम'}`,'h',0,'nw')})}
/* ---------- + : फोटो खींचकर काम देना ---------- */
let cam=null;const camOff=()=>{cam?.getTracks().forEach(t=>t.stop());cam=null};
async function camOn(){camOff();const o=S.sn;try{const m=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:{ideal:'environment'},width:{ideal:1280},height:{ideal:1280}}});if(S.sn!==o||o.step!=='cam'||S.sheet?.k!=='snap'){m.getTracks().forEach(t=>t.stop());return}cam=m;draw()}catch(e){console.warn('cam',e?.name);if(S.sn===o&&o.step==='cam'){o.step='file';draw()}}}
const eye=()=>{const v=$('vw');if(v&&cam&&v.srcObject!==cam){v.srcObject=cam;v.play().catch(()=>{})}};
document.addEventListener('visibilitychange',()=>{if(S.sheet?.k!=='snap'||S.sn?.step!=='cam')return;document.hidden?camOff():camOn()});
function snapPic(url){if(!S.sn)return;camOff();const id=uid();Object.assign(S.sn,{step:'pic',url,id,t:Date.now(),view:keep(id,url)});talkNow()}
/* फोटो खिंचते ही माइक खुद चालू; चुप होते ही खुद बंद */
function talkNow(){S.T=S.live='';S.held=S.hold=false;S.auto=true;draw();if(AI.dic&&!S.typed&&!S.sn.items.some(x=>x.title))listen()}
function snapTalk(t){const o=S.sn;if(o.step!=='pic')return draw();const base={sids:[],pri:'n',rep:false,per:'d',date:day(0),due:''},last=o.items.at(-1),Q=L.cut(t).flatMap(x=>L.parse(x,base)).map(x=>({...x,dept:x.dept||L.guess(x.title)}));
 if(!Q.length){const w=L.called(t);if(w.length&&last){const E=o.items.filter(x=>!x.sids.length);for(const x of E.length?E:[last])x.sids=[...new Set([...x.sids,...w])]}else toast('कुछ समझ नहीं आया, माइक दबाकर फिर बोलो');return draw()}
 let w=last?.sids||[];for(const x of Q){if(x.sids.length)w=x.sids;else x.sids=[...w]}o.items=[...o.items.filter(x=>x.title.trim()),...Q];draw();if(!smart())return;
 asking++;S.busy='t';draw();understand(t).then(P=>{store.cfg.ai=true;const n=o.items.indexOf(Q[0]);if(S.sn!==o||!P.length||n<0||Q.some(x=>x.z||!o.items.includes(x)))return;o.items.splice(n,Q.length,...P.map(x=>({...x,sids:x.sids.length?x.sids:[...Q[0].sids]})))}).catch(e=>console.warn('ai',e?.message)).finally(()=>{if(!--asking&&S.busy==='t')S.busy='';draw()})}
/* हर मेंबर के लिए फोटो की अपनी copy, ताकि सिर्फ उसी को दिखे */
const withPic=x=>{if(!x.pic0)return{};const m={};for(const s of x.sids)m[s]=uid();got(x.pic0).then(u=>{if(u)for(const s in m){keep(m[s],u);savePic(m[s],u,x.pt,s).catch(()=>{})}}).then(draw).catch(()=>{});return{pic:m,pt:x.pt}};
function snapGo(shut,g){const o=S.sn;let I=o.items.filter(x=>x.title.trim()).map(x=>({title:x.title.trim(),dept:x.dept||'',sids:x.sids,pri:x.pri||'n',per:x.per||'d',rep:!!x.rep,date:x.date||day(0),due:'',...(o.url?{pic0:o.id,pt:o.t}:{})}));if(!I.length)return;if(!shut&&!g&&I.some(x=>x.sids.length)&&askWhen('snap',I.filter(x=>x.sids.length)))return;if(g)I=I.map(x=>x.sids.length?secd(x,g.k,g.rp):x);if(S.mic)AI.dic?.stop().catch(()=>{});
 if(o.url){keep(o.id,o.url);savePic(o.id,o.url,o.t).catch(()=>{})}const G=shut?[]:I.filter(x=>x.sids.length),N=I.filter(x=>!G.includes(x));S.sn=null;S.sheet=null;S.T=S.live='';
 undoable(G.length?(G.length>1?G.length+' काम दे दिए':'काम दे दिया')+(N.length?`, ${N.length} जमा में रखे`:''):'जमा काम में रख दिया',()=>{for(const {pic0,...x} of G)store.put('tasks',uid(),{...x,...withPic({...x,pic0}),st:{}});if(N.length)toBox(N);if(G.length)told(G)});S.tab=G.length?'h':'bx';view.off=0}
async function ownPic(f,k){openOwn();draw();const now=Date.now(),id=uid();let url;try{url=await shrink(f)}catch{return toast('ये फोटो नहीं खुली, दूसरी खींचो')}try{await savePic(id,url,now)}catch{return toast('फोटो सेव नहीं हुई')}if(!S.ow)return;const o=S.ow;o[k==='new'?(o.a?'z':'a'):k]={id,t:now};draw()}
/* बोला हुआ जहाँ सुधारना है वो पेज, और नया खाना सामने */
function shown(t){S.sheet=null;S.tab=t;if(t==='add'){S.F.mode='';S.F.dp=[]}view.off=0;draw();const E=document.querySelectorAll('main textarea');E[E.length-1]?.closest('.edl').scrollIntoView({block:'center'})}
async function think(e){const t=S.T.trim();S.T=S.live='';if(!t)return toast('पहले बोलो या लिखो');if(!S.me)return;if(S.sheet?.k==='snap')return snapTalk(t);if(S.sheet?.k==='note'){S.nx=(S.nx+' '+t).trim();return draw()}if(role()==='team'){openOwn();S.ow.title=(S.ow.title+' '+t).trim();return draw()}
 const F=S.F,base={sids:[],pri:'n',rep:false,per:'d',date:day(0),due:''},Q=L.parse(t,S.who?{...F,sids:[]}:base);if(!Q.length){toast('कुछ समझ नहीं आया, फिर से बोलो');return draw()}S.said=t;S.pick=-1;
 if(S.who){toCart(Q,e);if(e)shown('add');return}
 const ids=toBox(e?Q.map(x=>({...x,e:1})):Q);if(e)shown('bx');else draw();if(!smart())return;
 asking++;S.busy='t';let P;try{P=await understand(t);store.cfg.ai=true}catch(e){failed(e)}if(!--asking&&S.busy==='t')S.busy='';
 /* इस बीच आपने छेड़ा न हो तभी बदलते हैं */
 const B=store.cfg.box||[],M=B.filter(x=>ids.includes(x.id)&&!x.z);if(P?.length&&M.length===ids.length){const i=B.indexOf(M[0]),by=M[0].by;store.cfg.box=[...B.slice(0,i),...P.map(x=>({id:uid(),by,title:x.title,dept:x.dept,sids:x.sids,pri:x.pri,per:x.per,rep:x.rep,date:x.date,on:x.sids.length>0})),...B.slice(i).filter(x=>!ids.includes(x.id))];S.pick=-1;store.save()}draw()}
async function more(quiet){if(S.busy||!smart())return;S.busy='n';draw();try{const items=await newIdeas();store.cfg.sug={d:day(0),items};store.cfg.ai=true;store.save();if(!quiet&&!items.length)toast('AI के पास अभी नया सुझाव नहीं है')}catch(e){const m=failed(e);if(!quiet)toast(m)}S.busy='';if(S.tab==='sg')load();draw()}
/* ओनर अपनी चाबी खुद डालता है: पहले जाँचते हैं, चले तभी रखते हैं */
async function aiOn(k){if(S.me!=='owner'||S.busy)return;if(k.length<20)return toast('पूरी चाबी पेस्ट करो');S.busy='k';draw();try{await tryKey(k);store.cfg.gk=k;store.save();S.busy='';toast('AI चालू हो गई');more()}catch(e){S.busy='';toast(e?.message||'नहीं चला, फिर कोशिश करो')}draw()}
/* ओनर के आते ही दिन में एक बार, अगर वो AI पहले चला चुका है */
let tried='';function daily(){if(S.me==='owner'&&smart()&&(store.cfg.ai||store.cfg.gk)&&!store.demo&&store.cfg.sug?.d!==day(0)&&tried!==day(0)&&L.tasks().length>2){tried=day(0);more(true)}}
function wire(){const d=AI.dic;if(!d||wire.on===d)return;wire.on=d;S.typed=false;d.onPartial(({text})=>{S.live=text||'';draw()});d.onFinal(({text})=>{S.T=(S.T+' '+text).trim();S.live='';if(!S.mic&&!S.hold)return think(1);draw()});d.onState(({state,error})=>{if(error&&S.mic&&MIC[error]&&!(S.hold&&error==='no-speech'))toast(MIC[error]);const was=S.mic;S.mic=state==='listening';if(S.mic&&S.held&&!S.hold){d.stop().catch(()=>{})}
 if(!S.mic){if(d===AI.chrome&&S.live)S.T=(S.T+' '+S.live).trim();S.live=''}
 /* बीच में रुककर सोचा तो Chrome चुप हो जाता है: उंगली दबी है तो फिर से सुनो */
 if(was&&!S.mic&&S.hold&&(!error||error==='no-speech')){listen();return}
 if(was&&!S.mic&&S.T.trim())think(1);draw()})}

/* ---------- backup ---------- */
const packed=()=>JSON.stringify({app:'prachi-staff',v:1,at:Date.now(),db:{...store.DB,config:{...store.DB.config,main:{...store.cfg,gk:undefined}},logs:Object.fromEntries(Object.entries(store.DB.logs).map(([k,{a,z,p,...l}])=>[k,l]))}});
/* बाहर से आई file को जाँचकर ही लेते हैं */
function restore(txt){let d;try{const x=JSON.parse(txt);if(x.app!=='prachi-staff')throw 0;d=x.db;const c=d.config.main,obj=o=>o&&typeof o==='object'&&!Array.isArray(o),okd=s=>/^\d{4}-\d\d-\d\d$/.test(s);
  if(!/^\d{4}$/.test(c.ownerPin)||![c.staff,c.depts,c.tpl].every(Array.isArray)||![d.tasks,d.logs,d.att].every(obj))throw 0;if(!obj(d.notes))d.notes={};
  c.staff=c.staff.filter(s=>s?.id&&s.name).map(s=>({id:String(s.id),name:String(s.name),pin:String(s.pin)}));
  c.box=(Array.isArray(c.box)?c.box:[]).filter(x=>obj(x)&&typeof x.title==='string'&&Array.isArray(x.sids)&&L.PER[x.per]&&okd(x.date)&&x.id);
  for(const [k,t] of Object.entries(d.tasks)){if(!obj(t)||!Array.isArray(t.sids)||!okd(t.date)||typeof t.title!=='string'){delete d.tasks[k];continue}if(!L.PER[t.per])t.per='d';if(t.due&&!okd(t.due))t.due='';for(const s in t.st||{})if(!L.ST[t.st[s]])delete t.st[s]}
  for(const [k,l] of Object.entries(d.logs))if(!obj(l)||!L.ST[l.s])delete d.logs[k];
  for(const [k,a] of Object.entries(d.att))if(!obj(a)||!okd(a.date)||typeof a.ms!=='number')delete d.att[k];
  for(const [k,n] of Object.entries(d.notes))if(!obj(n)||typeof n.ms!=='number')delete d.notes[k]}catch{return toast('ये सही backup नहीं है')}
 if(cloud&&!store.demo){const c=d.config.main,o=store.cfg.ownerPin,P=[c.managerPin,...c.staff.map(s=>s.pin)].filter(Boolean);if(P.includes(o)||new Set(P).size!==P.length)return toast('Backup में किसी का PIN ओनर जैसा है। पहले ओनर का PIN बदलो');c.ownerPin=o}
 const gk=store.cfg.gk;delete d.config.main.gk;if(gk)d.config.main.gk=gk;
 undoable('Backup वापस आ गया',()=>{store.DB=d;store.save()})}

const task=()=>L.T(S.sheet.t),flip=(a,x)=>a.includes(x)?a.filter(y=>y!==x):[...a,x];
/* जिन कामों में समय नहीं बोला, उनके लिए पूछना। true = पूछ लिया, रुको */
const askWhen=(give,D)=>{const N=D.filter(x=>!L.said(x));if(!N.length)return false;$('toast').hidden=true;S.sure={give,n:N.length>1?N.length+' काम':N[0].title,pri:D.some(x=>x.pri==='h')?'h':'n'};return true};
const secd=(y,k,rp,pri)=>{const x=pri?{...y,pri}:y;return L.said(x)?x:{...x,per:k==='r'?'d':k,rep:k==='r'||(k!=='d'&&!!rp),...(k==='d'?{}:{date:day(0)})}};
function send(g){const typed=S.F.txt.trim();if(typed){const Q=L.parse(typed,{...S.F,sids:[]});S.F.txt='';if(!Q.length)return toast('काम भी लिखो');toCart(Q);return}settleAll('cart');const D=draft();if(!D.length)return toast('पहले काम पर टिक करो या लिखो');if(!S.F.sids.length&&S.F.from==='d')return toast('पहले नाम दबाओ, किसको देना है');if(!S.F.sids.length){const N=D.filter(x=>!x.box);if(!N.length)return toast('ऊपर नाम चुनो, किसको देना है');undoable((N.length>1?N.length+' काम जमा कर दिए':'काम जमा कर दिया')+', नाम बाद में चुनना',()=>toBox(N));S.F=fresh();S.tab='bx';return}
 if(!g&&askWhen('send',D))return;if(g)D.forEach((x,i)=>D[i]=secd(x,g.k,g.rp,g.pri));const n=D.length,later=D.every(x=>x.date>day(0));undoable((later?'आगे के दिन के लिए ':'')+(n>1?n+' काम दे दिए':'काम दे दिया'),()=>{for(const {box:_,pic0,...x} of D)store.put('tasks',uid(),{...x,...withPic({...x,pic0}),st:{}});unbox(D.map(x=>x.box).filter(Boolean));told(D)});S.F=fresh();S.sheet=null;S.tab='p';view.off=0;S.per=L.sec(D[0]);const w=[...new Set(D.flatMap(x=>x.sids))];S.open=w.length===1?w[0]:''}

const MIC={'no-speech':'आवाज़ नहीं आई, माइक दबाकर फिर बोलो',network:'माइक के लिए internet चाहिए','audio-capture':'इस मशीन में माइक नहीं मिला',dismissed:'माइक नहीं चला, फिर दबाओ',aborted:'माइक नहीं चला, फिर दबाओ'};
const listen=()=>AI.dic.start().catch(e=>{const m=MIC[e?.code];S.mic=false;
 /* Claude वाला माइक न चले तो Chrome वाला लगाओ */
 if(!m&&AI.chrome&&AI.dic!==AI.chrome){AI.dic=AI.chrome;wire();toast('माइक एक बार फिर दबाओ');return draw()}if(!m||e.code==='audio-capture')S.typed=true;toast(m||'माइक की इजाज़त नहीं मिली ('+(e?.code||e?.name||'?')+')। Allow करके फिर खोलो');draw();$('ait')?.focus()});
/* उस महीने का पूरा data मँगाता है */
const month=()=>{if(!cloud||store.demo)return;const x=new Date();x.setDate(1);x.setMonth(x.getMonth()+S.hm);cloud.older(`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}`).catch(()=>toast('पुराना हिसाब नहीं आया, internet देखो'))};
/* काम हटाना: जिस पर कुछ हुआ हो वो लिस्ट से हटता है पर हिसाब में गिना रहता है */
const drop=id=>{const t=L.T(id);if(!t)return;t.own?L.putT(id,{gone:day(0)}):t.rep&&t.date<day(0)?store.put('tasks',id,{end:day(-1)}):Object.values(t.st||{}).includes('f')||Object.values(store.DB.logs).some(l=>l.tid===id&&l.s==='f')?store.put('tasks',id,{gone:day(0)}):store.del('tasks',id)};
const A={
 /* दबाते ही माइक चालू (start() इसी click में बुलाना ज़रूरी है) */
 ai(d){if(!crew().length)return;Object.assign(S,{T:'',live:'',said:'',who:!!d.w,pick:-1,sheet:{k:'ai'}})},think(){think()},more(){more()},
 mic(){},
 ptick(d){const x=cur()[d.i];if(!x.sids.length)return A.pwho(d);x.on=!x.on;x.z=1;if(boxing())store.save()},pwho(d){S.pick=S.pick===+d.i?-1:+d.i},pset(d){const x=cur()[d.i];x.sids=flip(x.sids,d.id);x.on=x.sids.length>0;x.z=1;if(boxing())store.save()},bxdel(d){const x=box()[d.i];S.pick=-1;if(x)undoable('हटा दिया',()=>unbox([x.id]))},
 pno(d){const x=S.G[d.i],no={...store.cfg.no};for(const s of x.sids)no[L.skey(x.title,s)]=day(8);store.cfg.no=no;store.save();S.G.splice(d.i,1);S.pick=-1;toast('एक हफ्ते नहीं दिखाऊँगा')},
 pgive(g){if(boxing())settleAll('box');let D=cur().filter(x=>x.on&&x.sids.length);if(!D.length)return;if(!g?.sec&&askWhen('p',D))return;if(g?.sec)D=D.map(x=>secd(x,g.k,g.rp,g.pri));undoable(D.length>1?D.length+' काम दे दिए':'काम दे दिया',()=>{for(const x of D)store.put('tasks',uid(),{title:x.title,dept:x.dept||'',sids:x.sids,pri:x.pri,per:x.per,rep:!!x.rep,date:!x.date||x.date<day(0)?day(0):x.date,due:'',...(x.ph?{ph:true}:{}),...withPic(x),st:{}});if(boxing())unbox(D.map(x=>x.id));told(D)});if(boxing()){S.pick=-1;S.sheet=null;return}
  S.sheet=null;S.T='';S.tab='p';view.off=0;S.per=L.sec(D[0]);const w=[...new Set(D.flatMap(x=>x.sids))];S.open=w.length===1?w[0]:''},
 eon(d){const x=lof(d.l)[d.i];if(x){x.e=1;x.z=1;S.edit=1}},eok(d){const x=lof(d.l)[d.i];if(!x)return;x.z=1;settle(d.l,x);if(!x.title){if(d.l==='box')unbox([x.id]);else S.F.cart.splice(+d.i,1)}else if(d.l==='box')store.save()},
 unpunch(d){const a=L.punches(d.id).at(-1);if(a)undoable((a.k==='i'?'IN':'OUT')+' हटा दिया',()=>store.del('att',a.id))},
 undo(){if(S.sheet?.k!=='ai')S.sheet=null;undoFn?.();undoFn=null;$('toast').hidden=true},close(){if(S.mic)AI.dic?.stop().catch(()=>{});if(S.sheet?.k==='note'&&S.nx.trim())return saveNote();if(S.sheet?.k==='own'&&(S.ow?.title.trim()||S.ow?.a||S.ow?.z))return saveOwn('n');if(S.sheet?.k==='snap'){camOff();if(S.sn.items.some(x=>x.title.trim()))return snapGo(true);S.sn=null}S.sheet=null},
 tri(){const was=S.sheet?.k==='tri';A.close();if(!was){S.sheet={k:'tri'};look()}},
 /* पहले बाकी काम भेज देता है, फिर नया रूप लगाकर app दोबारा खोलता है। PIN फिर से डालना होता है। */
 async update(){if(S.F.cart.length)return toast('पहले चुने हुए काम दे दो, फिर अपडेट करो');toast('अपडेट देख रहा हूँ…');const r=await fetchNew();if(r==='same')toast('App सबसे नई है · '+ver());if(r==='net')toast('अपडेट नहीं आया। Internet देखकर फिर दबाओ');if(r==='done'){if(cloud?.role)await Promise.race([cloud.idle(),new Promise(k=>setTimeout(k,5000))]).catch(()=>{});location.reload();return}draw()},demo(){undoFn=null;L.startDemo();S.first=S.pin=''},skip(){if(cloud&&!store.demo)return void online(()=>cloud.create(store.cfg.ownerPin));S.base='owner';enter('owner')},connect(){connect()},
 perm(d){if(S.me!=='owner')return;const c=store.cfg;S.shown=[...(S.shown||[]),d.k];c.perm={...c.perm,[d.k]:c.perm?.[d.k]===false};store.save()},
 out(){S.ow=null;camOff();S.sn=null;try{localStorage.removeItem(HERE)}catch{}if(Q.length)fire();if(cloud?.left&&!navigator.onLine)return toast('Internet आने दो, कुछ काम अभी भेजना बाकी है');undoFn=null;$('toast').hidden=true;if(store.demo&&!S.me){store.reload();if(cloud)store.cfg.ownerPin=S.link==='new'?null:'x'}if(cloud&&!store.demo){cloud.out();wipe()}Object.assign(S,{me:null,base:'',setup:'',sheet:null,per:'d',tab:'h',F:fresh(),open:''});view.off=0},
 openp(d){if(S.tab!=='p')S.per='d';S.tab='p';S.open=d.id;view.off=0},per(d){A.close();if(role()==='team'&&d.k==='r'){S.per='d';S.tab='rj';view.off=0;return}S.per=d.k;if(role()==='team')S.tab='h';else if(S.tab!=='p'){S.tab='p';S.open=''}view.off=0},tab(d){A.close();S.pick=-1;S.tab=d.k;if(d.k==='h'){S.per='d';S.hw=''}S.lv='';S.hy=0;if(d.k==='sg')load();if(d.k==='nf'&&cloud?.push.ready&&!store.demo)cloud.push.who().then(w=>{S.pn=w;draw()}).catch(()=>{});S.hs='';S.hm=0;if(d.k==='hs'&&role()!=='team')month();view.off=0;if(d.k==='nt'){if(cloud?.push.ready&&role()!=='team'&&!store.demo)cloud.push.who().then(w=>{S.pn=w;draw()}).catch(()=>{});const U=unread();S.neu=U.map(n=>n.id);for(const n of U)store.put('notes',n.id,{rd:{...n.rd,[S.me]:1}})}},off(d){view.off+=+d.n},
 vib(){vib.on=!vib.on;try{localStorage.setItem('prachi-vib',vib.on?'1':'0')}catch{}hap(30);toast(vib.on?'वाइब्रेशन चालू':'वाइब्रेशन बंद')},flip(){A.mode({k:document.documentElement.classList.contains('dark')?'light':'dark'})},mode(d){try{d.k?localStorage.setItem('prachi-mode',d.k):localStorage.removeItem('prachi-mode')}catch{}__mode()},
 punch(){const s=S.me,l=L.punches(s).at(-1),i=l?.k==='i',ms=Date.now(),id=uid();if(l?.k==='o')return toast('आज की हाज़िरी लग चुकी है');store.put('att',id,{sid:s,date:day(0),k:i?'o':'i',ms,t:L.clock(ms)});toast((i?'OUT लग गया ':'IN लग गया ')+L.clock(ms),()=>store.del('att',id))},
 /* एक टच: पूरा या वापस। फोटो ज़रूरी हो तो फोटो वाला पेज खुलता है। */
 st3(d){const T=L.T(d.t),l=store.DB.logs[L.lid(d.t,d.s)]||{},k=L.st({...T,id:d.t},d.s);if(d.k===k||(d.k==='h'&&k==='b'))return;if(k==='f'){if(doer(d.s)&&l.c==='y')return toast('ये काम पास हो चुका है');undoable('वापस बाकी काम में आ गया',()=>finish(d.t,d.s,d.k));return}if(d.k==='f'&&doer(d.s)&&T.ph&&!l.z){S.sheet={k:'foto',t:d.t,s:d.s};return}A.set({...d})},
 /* सुझाव: एक टच में दे दो */
 dno(){S.dn=!S.dn},sgo(){S.sug=!S.sug},
 /* + : कैमरा → फोटो → माइक अपने आप → फोटो के नीचे काम */
 snap(){if(!crew().length)return A.compose();if(S.sheet?.k==='snap'){camOff();S.sheet=null;S.sn=null;return}A.close();const o=S.tab==='p'&&man(S.open)?[S.open]:[];S.sn={step:'cam',items:[{title:'',dept:'',sids:o}]};S.sheet={k:'snap'};camOn()},
 snap2(){S.sn.step='cam';camOn()},shot(){const v=$('vw');if(!v?.videoWidth)return toast('एक पल रुको, कैमरा खुल रहा है');const k=Math.min(1,800/Math.max(v.videoWidth,v.videoHeight)),c=document.createElement('canvas');c.width=v.videoWidth*k;c.height=v.videoHeight*k;c.getContext('2d').drawImage(v,0,0,c.width,c.height);snapPic(c.toDataURL('image/jpeg',.6))},
 nosnap(){camOff();S.sn.step='pic';S.sn.url='';talkNow()},
 sndel(d){S.sn.items.splice(+d.i,1)},snadd(){S.sn.items.push({title:'',dept:'',sids:[...(S.sn.items.at(-1)?.sids||[])]})},
 snn(d){const x=S.sn.items[d.i],fresh1=S.sn.items.every(y=>!y.sids.length);x.z=1;if(d.id)x.sids=flip(x.sids,d.id);else{const T=staff().map(s=>s.id);x.sids=T.every(i=>x.sids.includes(i))?x.sids.filter(i=>!T.includes(i)):[...new Set([...x.sids,...T])]}
  /* पहला नाम सब कामों पर लगता है, फिर जिसका अलग हो वो बदल लो */if(fresh1)for(const y of S.sn.items)y.sids=[...x.sids]},
 sngo(){snapGo()},sgive(d){const x=ideas().find(x=>L.nm(x.title)===L.nm(d.t));if(!x)return;if(!x.sids.length)return A.tab({k:'sg'});undoable(L.names(x.sids)+' को काम दे दिया',()=>{store.put('tasks',uid(),{title:x.title,dept:x.dept||'',sids:x.sids,pri:x.pri,per:x.per,rep:!!x.rep,date:x.date||day(0),due:'',st:{}});told([x])})},
 giveto(d){S.sheet=null;S.F={...fresh(),sids:[d.id],from:'s'};S.tab='add'},
 aioff(){undoable('AI बंद कर दी',()=>{delete store.cfg.gk;store.save()})},
 newrep(){S.F={...fresh(),rep:true};S.tab='add'},
 /* भेजो: बाद की फोटो हो तो काम पूरा करके ओनर को खबर, सिर्फ पहले की हो तो वो पहुँच चुकी है */
 hy(d){S.hy=+d.n},sown(d){const me=S.me,t=d.v;if(role()!=='team')return;if(L.list(me).some(x=>L.nm(x.title)===L.nm(t)))return toast('ये काम आपकी लिस्ट में है');const id=uid();undoable('आज के काम में जुड़ गया',()=>{L.newOwn(id,me,{title:t});note('boss',`${L.dn(man(me))} अपने मन से कर रहे हैं: ${t}`,'h',0,'nw')})},
 fsend(d){const T=L.T(d.t),l=store.DB.logs[L.lid(d.t,d.s)]||{};if(!T)return;if(L.st({...T,id:d.t},d.s)==='f'){S.sheet=null;return toast('ये काम भेज दिया है')}if(!l.a&&!l.z)return toast('पहले फोटो खींचो');if(l.z){S.sure={t:d.t,s:d.s};return}if(T.ph)return toast('बाद की फोटो भी खींचो, फिर भेजो');S.sheet=null;toast('पहले की फोटो ओनर को पहुँच गई')},
 foto(d){S.sheet={k:'foto',t:d.t,s:d.s}},ask(d){S.sheet={k:'ask',t:d.t,s:d.s}},info(d){S.sheet={k:doer(d.s)?'info':'edit',t:d.t,s:d.s}},
 lp(d){if(S.tab==='nt'&&d.t){S.pk=[d.t];return}if(d.n){S.sheet={k:'opt',id:d.n};return}if(d.tp){if(S.me==='owner')S.sheet={k:'tp',kd:d.tp,i:d.ti,id:d.tp+d.ti,full:1};return}if(role()!=='team'&&can('del')&&['h','p','dn'].includes(S.tab)){S.pk=[d.t];return}A.nopen(d)},nopen(d){S.nx='';S.sheet={k:'note',t:d.t,s:d.s,all:d.all?1:0}},nsave(){if(!S.nx.trim())return toast('पहले लिखो या माइक दबाकर बोलो');saveNote()},ndel(d){const l=store.DB.logs[d.key];if(!l?.nt?.[d.id]||l.nt[d.id].w!==S.me)return;const nt={...l.nt};delete nt[d.id];undoable('नोट हटा दिया',()=>store.put('logs',d.key,{nt}))},
 pass(d){const w=waits().find(x=>x.key===d.id);if(w)undoable('पास कर दिया',()=>{store.put('logs',d.id,{c:'y'});note(w.s.id,'पास हो गया: '+w.t.title,'h',0,'np')})},passall(){const W=waits(),by={};if(!W.length)return;undoable(W.length+' काम पास कर दिए',()=>{for(const w of W){store.put('logs',w.key,{c:'y'});(by[w.s.id]??=[]).push(w)}for(const s in by)note(s,by[s].length>1?by[s].length+' काम पास हो गए':'पास हो गया: '+by[s][0].t.title,'h',0,'np')})},redo(d){S.sheet={k:'redo',id:d.id}},
 redogo(d){const w=waits().find(x=>x.key===S.sheet.id);S.sheet=null;if(w)undoable('दोबारा करने को भेज दिया',()=>{const {t,s,l,key}=w;store.put('logs',key,{c:'n',s:'n',ft:0,rc:(l.rc||0)+1,z:undefined});L.putT(t.id,{redo:{...t.redo,[s.id]:d.v},...(t.rep?{}:{st:{...t.st,[s.id]:'n'}})});note(s.id,`दोबारा करो: ${t.title} (${d.v})`,'h',0,'nr')})},
 hm(d){S.hm=Math.min(0,S.hm+ +d.n);month()},hs(d){S.hs=d.id},fph(){S.F.ph=!S.F.ph},eph(){store.put('tasks',S.sheet.t,{ph:!task().ph})},
 async bksave(){try{if(cloud&&!store.demo)await cloud.older('all');await S.dl.save({filename:`prachi-staff-backup-${day(0)}.json`,data:packed()});store.cfg.bk=day(0);store.save();toast('Backup save हो गया')}catch{toast('Save नहीं हुआ, "कॉपी करो" से ले लो')}draw()},
 async bkcopy(){if(cloud&&!store.demo)await cloud.older('all').catch(()=>{});if(await copy(packed(),'Backup कॉपी हो गया, WhatsApp पर खुद को भेज दो')){store.cfg.bk=day(0);store.save();draw()}},
 /* जिसे काम करना है उससे एक बार पूछते हैं, ताकि गलती से दब गया तो काम पूरा न लग जाए */
 io(){if(L.punches(S.me,day(0)).at(-1)?.k==='i')S.sure={out:1};else{view.off=0;A.punch()}},outyes(){S.sure=null;view.off=0;A.punch()},
 /* फ़िल्टर और क्रम। क्रम इसी phone में याद रहता है। */
 sec(d){const team=role()==='team';if(S.tab!=='p')S.tab=team&&d.k==='r'?'rj':'h';S.per=team&&d.k==='r'?'d':d.k;view.off=0},sortq(){S.sure={sort:1}},whoq(){S.sure={who:1}},hwho(d){S.sure=null;S.hw=d.id},sort(d){S.sure=null;S.so=d.k;try{localStorage.setItem('prachi-so',d.k)}catch{}},
 sureno(){S.sure=null},grp(){S.sure.rp=!S.sure.rp},gpri(d){S.sure.pri=d.k;S.sure.pt=1},snpri(d){const x=S.sn?.items[d.i];if(x)x.pri=d.k},gsec(d){const x=S.sure;S.sure=null;if(!x?.give||(d.k==='r'&&S.me!=='owner'))return;const g={sec:1,k:d.k,rp:x.rp&&S.me==='owner',pri:x.pt?x.pri:''};if(x.give==='send')send(g);else if(x.give==='snap')snapGo(false,g);else A.pgive(g)},sureyes(){const x=S.sure;S.sure=null;if(x)A.set({...x,k:'f',ok:1})},
 set(d){if(d.k==='f'&&doer(d.s)&&L.T(d.t).ph&&!store.DB.logs[L.lid(d.t,d.s)]?.z)return toast('पहले नीचे "काम के बाद" की फोटो डालो');if(d.k==='f'&&doer(d.s)&&!d.ok){if(L.st({...L.T(d.t),id:d.t},d.s)!=='f'){$('toast').hidden=true;S.sure={t:d.t,s:d.s}}return}if(d.k==='f'||!S.sheet)S.sheet=null;undoable(d.k==='f'?'शाबाश! काम कर दिया':L.ST[d.k][0]+'',()=>finish(d.t,d.s,d.k));hap(30)},
 say(d){const u=new SpeechSynthesisUtterance(L.T(d.t).title);u.lang='hi-IN';u.rate=.9;speechSynthesis.cancel();speechSynthesis.speak(u)},
 compose(){if(S.sheet?.k==='snap'){camOff();S.sn=null;S.sheet=null}if(!crew().length){if(S.me==='owner')S.sheet={k:'person',id:''};else toast('पहले ओनर पैनल से टीम जोड़ो');return}A.close();const p=S.tab==='p',o=p&&man(S.open);
  /* चुने हुए काम न खोएँ: इसी page पर दोबारा दबाया तो ऊपर लौटो */
  if(S.tab==='add'&&(S.F.cart.length||S.F.sids.length))Object.assign(S.F,{mode:'',dp:[],from:''});else S.F={...fresh(),per:p&&S.per!=='r'?S.per:'d',rep:!!p&&S.per==='r',sids:o?[S.open]:[]};S.tab='add'},
 fall(){const T=staff().map(s=>s.id),r=S.F.sids.filter(x=>!T.includes(x));S.F.sids=T.every(x=>S.F.sids.includes(x))?r:[...r,...T]},fmode(d){A.fromDl();S.F.mode=d.k;S.F.dp=[]},fdep(d){A.fromDl();S.F.mode='dp';S.F.dp=[d.id]},
 fromDl(){if(S.tab!=='dl')return;if(!(S.F.from==='d'&&S.F.cart.length))S.F={...fresh(),from:'d'};S.tab='add'},
 fback(){const F=S.F;if(F.dp.length>1)F.dp=F.dp.slice(0,-1);else if(F.from==='d'){F.dp=[];S.tab='dl'}else if(F.from==='s'&&!F.mode)S.tab='tm';else{F.dp=[];F.mode=''}},
 async ntest(){try{const n=await cloud.push.send('me','प्राची टास्क','नोटिफिकेशन सही चल रहा है');toast(n?'भेज दिया, ऊपर देखो':'नहीं गया, थोड़ी देर बाद फिर दबाओ')}catch(e){console.warn(e);toast('नहीं गया, internet देखो')}},
 msg(d){S.ms=d.id?[d.id]:[];S.sheet={k:'msg',id:d.id||''}},mpick(d){S.ms=flip(S.ms,d.id)},mall(){S.ms=S.ms.length===crew().length?[]:crew().map(s=>s.id)},
 opt(d){const id=d.id;S.sheet=null;if(d.k==='msg')return A.msg({id});if(d.k==='pin')return A.person({id});view.off=0;if(d.k==='see')return A.openp({id});if(d.k==='hs'){S.tab='hs';S.hs=id;S.hm=0;month();return}A.giveto({id})},
 /* टीम: अपने मन का काम */
 ownsv(d){saveOwn(d.k)},
 pickbx(d){const c=S.F.cart,x=box().find(x=>x.id===d.id);if(!x)return;S.F.cart=c.some(y=>y.box===x.id)?c.filter(y=>y.box!==x.id):[...c,{title:x.title,dept:x.dept,box:x.id,...(x.pic0?{pic0:x.pic0,pt:x.pt}:{}),own:{per:x.per,pri:x.pri,rep:x.rep,date:x.date<day(0)?day(0):x.date}}]},
 fmore(){S.F.more=!S.F.more;if(S.F.more)setTimeout(()=>document.querySelector('main [data-a=fmore]')?.scrollIntoView({block:'center'}),0)},
 fs(d){S.F.sids=flip(S.F.sids,d.id)},
 dp(d){S.F.dp=[...S.F.dp.slice(0,+d.l),...(d.id?[d.id]:[])]},pick(d){const c=S.F.cart,i=c.findIndex(x=>x.title===d.v);S.F.cart=i<0?[...c,{title:d.v,dept:d.d}]:c.filter((_,n)=>n!==i)},uncart(d){S.F.cart.splice(+d.i,1)},
 fd(d){S.F.date=day(+d.n)},fpri(d){S.F.pri=d.k},fper(d){S.F.per=d.k},frep(){S.F.rep=!S.F.rep},
 copy(d){copy(L.report(!!d.r))},
 ewho(d){const a=flip(task().sids,d.id);if(!a.length)return toast('कम से कम एक नाम रखो');const now=!task().sids.includes(d.id)&&task();store.put('tasks',S.sheet.t,{sids:a});if(now)told([{title:now.title,sids:[d.id]}]);if(!a.includes(S.sheet.s))S.sheet.s=a[0]},
 eper(d){const id=S.sheet.t,k=d.k==='r'?'d':d.k,was=L.sec(task());if(was===d.k)return;L.shift(id,k);if(d.k==='r')store.put('tasks',id,{rep:true});else if(was==='r')store.put('tasks',id,{rep:false,date:day(0)})},epri(d){store.put('tasks',S.sheet.t,{pri:d.k})},erep(){store.put('tasks',S.sheet.t,{rep:!task().rep})},
 deltask(){if(!can('del'))return;const id=S.sheet.t;S.sheet=null;undoable('काम हटा दिया',()=>drop(id))},
 /* दबाकर रखो तो चुनना शुरू, फिर टैप से और चुनो */
 pkno(){S.pk=null},pknote(){const id=S.pk[0],c=[...document.querySelectorAll('main .pks')][0]?.dataset;S.pk=null;if(c)A.nopen({t:id,s:c.s,all:c.all})},pkdel(){if(S.tab==='nt'){const P=S.pk||[];S.pk=null;/* 2 = सिर्फ मेरी लिस्ट से हटा */return undoable(P.length>1?P.length+' नोटिफिकेशन हटा दिए':'नोटिफिकेशन हटा दिया',()=>P.forEach(id=>{const n=store.DB.notes[id];n&&store.put('notes',id,{rd:{...n.rd,[S.me]:2}})}))}if(S.pk?.length)S.sure={del:S.pk.length}},
 pkyes(){const P=S.pk||[];S.sure=null;S.pk=null;if(!can('del')||!P.length)return;undoable(P.length>1?P.length+' काम हटा दिए':'काम हटा दिया',()=>P.forEach(drop))},
 /* PIN, नाम और मेंबर: सिर्फ ओनर पैनल से */
 person(d){if(S.me!=='owner')return;S.sheet={k:'person',id:d.id}},delst(d){if(S.me!=='owner')return;S.sheet=null;undoable('मेंबर हटा दिया',()=>{store.cfg.staff=staff().filter(s=>s.id!==d.id);S.F.sids=[];store.save()})},
 /* विभाग और काम: एक लाइन पर नाम, जगह, हटाना */
 lv(d){S.lv=d.id;scrollTo(0,0)},tcol(d){const x=S.sheet;if(x.k==='tadd'){x.c=+d.c;return}const o=dep(x.i);if(o){o.c=+d.c;store.save()}},tadd(d){if(S.me!=='owner')return;S.sheet={k:'tadd',kd:d.k,i:d.id,id:d.k+d.id}},
 tp(d){S.sheet={k:'tp',kd:d.k,i:d.id,id:d.k+d.id}},
 tpmv(d){const {kd,i}=S.sheet,c=store.cfg,sw=(a,p,q)=>{[a[p],a[q]]=[a[q],a[p]]};if(kd==='var'){const [D,k]=i.split('|'),v=dep(D).v,q=+k+ +d.n;if(!v[q])return toast(d.n<0?'सबसे ऊपर है':'सबसे नीचे है');sw(v,+k,q);S.sheet.i=D+'|'+q;S.sheet.id='var'+S.sheet.i}
  else{const a=kd==='tpl'?c.tpl:c.depts,x=a.find(y=>y.id===i),P=a.filter(y=>kd==='tpl'?y.dept===x.dept:(y.p||'')===(x.p||'')),y=P[P.indexOf(x)+ +d.n];if(!y)return toast(d.n<0?'सबसे ऊपर है':'सबसे नीचे है');sw(a,a.indexOf(x),a.indexOf(y))}store.save();toast(d.n<0?'ऊपर किया':'नीचे किया')},
 tpdel(){const {kd,i}=S.sheet;S.sheet=null;if(kd==='dep')return A.deldp({id:i});undoable('हटा दिया',()=>{if(kd==='var'){const [D,k]=i.split('|');dep(D).v.splice(+k,1)}else store.cfg.tpl=store.cfg.tpl.filter(x=>x.id!==i);store.save()})},
 deldp(d){S.F.dp=[];undoable('विभाग हटा दिया',()=>{const c=store.cfg,k=new Set([d.id]);let n;do{n=k.size;c.depts.forEach(x=>k.has(x.p)&&k.add(x.id))}while(k.size>n);c.depts=c.depts.filter(x=>!k.has(x.id));c.tpl=c.tpl.filter(x=>!k.has(x.dept));store.save()})},
 master(){const c=store.cfg,m=master(),have=new Set(kids('').map(d=>L.nm(d.name))),k=new Set(m.depts.filter(d=>!d.p&&!have.has(L.nm(d.name))).map(d=>d.id));if(!k.size)return toast('सब मुख्य विभाग पहले से हैं');m.depts.forEach(d=>k.has(d.p)&&k.add(d.id));c.depts.push(...m.depts.filter(d=>k.has(d.id)));c.tpl.push(...m.tpl.filter(t=>k.has(t.dept)));store.save();toast('विभाग वापस आ गए')}
};
S.tpv=x=>x.kd==='var'?(([d,n])=>dep(d)?.v?.[+n])(x.i.split('|')):x.kd==='tpl'?(y=>y&&(x.full?L.tt(y):y.title))(store.cfg.tpl.find(y=>y.id===x.i)):dep(x.i)?.name;
const TOP=new Set(['fdep','tab','openp','per','out','demo','skip','hs','dp','fback','fmode','compose','opt','newrep','giveto','sngo']);
let swiped=false;
/* हर बटन दबाने पर हल्का वाइब्रेशन। माइक और देर तक दबाने का अपना है। */
document.addEventListener('click',e=>{if(swiped)return;const b=e.target.closest?.('button,label,summary,[data-a]');if(b&&!b.disabled&&!b.matches('.mic,.sure'))hap(15)},true);
document.addEventListener('click',e=>{if(swiped){swiped=false;e.preventDefault();return}if(e.target===$('veil')){A.close();return draw()}
 if(S.pk&&!S.sure){const c=e.target.closest('main [data-lp][data-t]');if(c){e.preventDefault();const id=c.dataset.t;S.pk=S.pk.includes(id)?S.pk.filter(x=>x!==id):[...S.pk,id];if(!S.pk.length)S.pk=null;return draw()}if(!e.target.closest('.pkb'))S.pk=null}
 const b=e.target.closest('[data-a]');if(!b)return;const a=b.dataset.a,me=S.me;if(a==='mic')return;H.bar=!!b.closest('#bn,.dw,.fb');A[a](b.dataset);TOP.has(a)||me!==S.me?go():draw();if(a==='ai')$('ait')?.focus();if(a==='eon'){const f=(S.sheet?$('dlg'):$('root')).querySelector(`[data-et="${b.dataset.l}"][data-i="${b.dataset.i}"]`);f?.focus();f?.setSelectionRange(f.value.length,f.value.length)}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&S.sure){S.sure=null;return draw()}if(e.key==='Escape'&&S.sheet){A.close();draw()}
 if(e.key==='Enter'&&'et'in e.target.dataset){e.preventDefault();e.target.blur();A.eok({l:e.target.dataset.et,i:e.target.dataset.i});draw()}});

/* माइक: कीबोर्ड वाले माइक जैसा। दबाकर रखो तो सुनता है, छोड़ते ही बंद। बटन और पेज अपनी जगह रहते हैं। */
let ht=null;
const holdOn=()=>{ht=null;$('toast').hidden=true;S.held=S.hold=true;S.T=S.live='';S.pick=-1;S.who=S.tab==='add'&&!S.sheet;hap(25);document.documentElement.classList.add('talking');listen();draw()};
const holdOff=()=>{if(ht){clearTimeout(ht);ht=null;toast('माइक दबाकर रखो और बोलो');return}if(!S.hold)return;S.hold=false;document.documentElement.classList.remove('talking');if(S.mic)AI.dic.stop().catch(()=>{});draw()};
const onMic=e=>e.target.closest?.('button.mic');
document.addEventListener('pointerdown',e=>{swiped=false;if(!e.isPrimary||e.button||!onMic(e))return;if(S.sheet?.k==='snap'&&S.sn.step!=='pic')return toast('पहले फोटो खींचो, या "बिना फोटो बोलो" दबाओ');if(S.mic&&!S.hold){AI.dic.stop().catch(()=>{});return}S.auto=false;if(!AI.dic||S.typed){if(role()==='team'){openOwn();draw();return}A.ai({w:S.tab==='add'?1:0});draw();return}clearTimeout(ht);ht=setTimeout(holdOn,120)});
document.addEventListener('pointerup',e=>{if(e.isPrimary)holdOff()},true);document.addEventListener('pointercancel',e=>{if(e.isPrimary){clearTimeout(ht);ht=null;holdOff()}},true);
/* इजाज़त का डिब्बा खुला या app पीछे गई */
addEventListener('blur',()=>{if(!S.mic)holdOff()});document.addEventListener('visibilitychange',()=>{if(document.hidden)holdOff()});
/* दबाए रखने पर Chrome का अपना menu, शब्द चुनना या Google वाली पट्टी न खुले */
document.addEventListener('touchstart',e=>{if(onMic(e))e.preventDefault()},{passive:false});
for(const n of ['contextmenu','selectstart','dragstart'])document.addEventListener(n,e=>{if(S.hold||onMic(e))e.preventDefault()});
document.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&onMic(e)){e.preventDefault();if(!e.repeat&&!S.hold&&AI.dic)holdOn()}});document.addEventListener('keyup',e=>{if((e.key===' '||e.key==='Enter')&&S.hold)holdOff()});

/* टीम के पेज पर दाएँ-बाएँ सरकाओ = अगला या पिछला टीम */
let sw=null;
/* काम पर देर तक दबाओ = आज/हफ्ता/महीना में ले जाओ */
let lp=null;const press=el=>{clearTimeout(lp?.tm);lp=null;sw=null;swiped=true;hap(20);A.lp(el.dataset);draw()};
document.addEventListener('pointerdown',e=>{const el=e.isPrimary&&e.button===0&&!S.sheet&&e.target.closest('[data-lp]');clearTimeout(lp?.tm);lp=el?{x:e.clientX,y:e.clientY,tm:setTimeout(()=>press(el),480)}:null});
document.addEventListener('pointermove',e=>{if(lp&&Math.hypot(e.clientX-lp.x,e.clientY-lp.y)>10){clearTimeout(lp.tm);lp=null}});
for(const n of ['pointerup','pointercancel','scroll'])document.addEventListener(n,()=>{clearTimeout(lp?.tm);lp=null},true);
document.addEventListener('contextmenu',e=>{const el=e.target.closest('[data-lp]');if(!el)return;e.preventDefault();if(!S.sheet)press(el)});
document.addEventListener('pointerdown',e=>{swiped=false;sw=e.isPrimary&&!S.sheet&&e.target.closest('[data-swipe]')&&!e.target.closest('.tabs,.hop')?{x:e.clientX,y:e.clientY}:null});
document.addEventListener('pointerup',e=>{if(!sw)return;const dx=e.clientX-sw.x,dy=e.clientY-sw.y;sw=null;if(Math.abs(dx)<70||Math.abs(dy)>Math.abs(dx)*.7)return;swiped=true;setTimeout(()=>swiped=false,60);
 const A=['',...crew().map(s=>s.id)],n=A[A.indexOf(S.open||'')+(dx<0?1:-1)];if(n!==undefined){S.open=n;go()}});
document.addEventListener('pointercancel',()=>sw=null);

document.addEventListener('input',e=>{if(e.target.id==='pin'){typed(e.target.value);return S.me?go():draw()}if('et'in e.target.dataset){const x=lof(e.target.dataset.et)[e.target.dataset.i];if(x){x.title=e.target.value;x.z=1}return}if('sn'in e.target.dataset){const x=S.sn?.items[e.target.dataset.sn];if(x){x.title=e.target.value;x.z=1;if(!x.dz)x.dept=L.guess(x.title)}return}if(e.target.id==='owt'&&S.ow){S.ow.title=e.target.value;return}if(e.target.id==='ntx'){S.nx=e.target.value;return}if(e.target.id==='ait')S.T=e.target.value;if(e.target.id==='cmd'){S.F.txt=e.target.value;paint($('send'),sendBox())}});
document.addEventListener('change',e=>{const t=e.target;if(t.dataset.et==='box'){store.save();return}
 if('restore'in t.dataset&&t.files[0]){t.files[0].text().then(x=>{restore(x);draw()}).catch(()=>toast('File नहीं खुली'));t.value='';return}
 if(t.id==='due'){S.F.due=t.value;draw()}
 if(t.id==='etitle'&&S.sheet&&t.value.trim()){L.putT(S.sheet.t,{title:t.value.trim()});draw()}if(t.id==='edue'&&S.sheet){store.put('tasks',S.sheet.t,{due:t.value});draw()}
 if('snap'in t.dataset&&t.files[0]){shrink(t.files[0]).then(snapPic).catch(()=>toast('ये फोटो नहीं खुली, फिर खींचो'));t.value='';return}
 if('snd'in t.dataset){const x=S.sn?.items[t.dataset.snd];if(x){x.dept=t.value;x.z=x.dz=1}return draw()}if('sn'in t.dataset)return draw();
 if('own'in t.dataset&&t.files[0]){const f=t.files[0],k=t.dataset.own;t.value='';ownPic(f,k);return}
 if('photo'in t.dataset&&t.files[0]){const {photo:k,t:tid,s:sid}=t.dataset,f=t.files[0],now=Date.now(),id=uid();t.value='';addPic(f,k,tid,sid,id,now)}});
async function addPic(f,k,tid,sid,id,now){let url;try{url=await shrink(f)}catch{return toast('ये फोटो नहीं खुली, दूसरी डालो')}
 try{await savePic(id,url,now)}catch{return toast('फोटो सेव नहीं हुई, फ़ोन में जगह देखो')}
 const T=L.T(tid);if(!T)return;const key=L.lid(tid,sid),add=()=>store.put('logs',key,{tid,sid,date:L.date(),s:L.st({...T,id:tid},sid),[k]:{id,t:now}});
 if(k==='z'&&doer(sid)){add();toast(S.sheet?.k==='foto'?'फोटो सेव हो गई, अब भेजो दबाओ':'फोटो सेव हो गई');if(S.sheet?.k!=='foto'&&L.st({...T,id:tid},sid)!=='f')S.sure={t:tid,s:sid}}else if(k==='z'){undoable('फोटो लग गई, काम पूरा',()=>{finish(tid,sid,'f');add()});if(['ask','foto'].includes(S.sheet?.k))S.sheet=null}else{add();toast('पहले की फोटो लग गई')}draw()}
document.addEventListener('submit',e=>{e.preventDefault();const f=e.target.dataset.f,v=i=>$(i)?.value.trim()||'',c=store.cfg;
 if(f==='gk')return aiOn(v('gk'));
 if(f==='add')send();if(f==='think')return think();if(f==='nredo'&&v(f))A.redogo({v:v(f)});if(f==='bktext'&&v(f)){restore(v(f));$(f)&&($(f).value='')}
 if(f==='msg'){const t=v('mtxt');if(!S.ms.length)return toast('पहले नाम चुनो');if(!t)return toast('संदेश लिखो');for(const s of S.ms)note(s,t,'nt',(S.me==='owner'?'ओनर':'मैनेजर')+' का संदेश');S.sheet=null;toast(on('nall')?'संदेश भेज दिया':'संदेश app में पहुँचा, phone पर खबर बंद है')}
 if(f==='person'){if(S.me!=='owner'){S.sheet=null;return draw()}const id=S.sheet.id,o=id==='owner'||id==='manager',s=man(id),n=v('pname'),p=v('ppin');if(!o&&!n)return toast('नाम लिखो');if(!/^\d{4}$/.test(p))return toast('PIN में 4 अंक डालो');if(taken(p,id))return toast('ये PIN किसी और का है, दूसरा डालो');
  if(o)c[id+'Pin']=p;else if(s){s.name=n;s.pin=p}else c.staff.push({id:uid(),name:n,pin:p});store.save();S.sheet=null;toast(o||s?'बदल गया':n+' जुड़ गया')}
 if(f==='tadd'){const t=v(f).replace(/\s+/g,' ');if(!t)return toast('नाम लिखो');if(S.me!=='owner')return;const {kd,i}=S.sheet;if(kd==='root'){if(kids('').some(x=>L.nm(L.short(x.name))===L.nm(t)))return toast('ये विभाग पहले से है');const id=uid(),col=S.sheet.c??kids('').length%6;undoable(t+' जुड़ गया',()=>{c.depts.push({id,name:t,p:'',c:col});store.save()});S.lv=id;S.sheet={k:'tadd',kd:'dep',i:id,id:'dep'+id}}
  else{if(kd==='dep'&&[...L.works(i).map(x=>x.title),...kids(i).map(x=>L.short(x.name))].some(x=>L.nm(x)===L.nm(t)))return toast('ये पहले से है');let g='';undoable(t+' जुड़ गया',()=>{g=L.inside(kd,i,uid);if(g)c.tpl.push({id:uid(),dept:g,title:t,f:1});store.save()});if(!g){S.sheet=null;return draw()}if(kd!=='dep')S.lv=g;S.sheet={k:'tadd',kd:'dep',i:g,id:'dep'+g}}draw();const e=$('tadd');if(e){e.value='';e.focus()}return}
 if(f==='tpn'&&v(f)){const {kd,i}=S.sheet,t=v(f);if(kd==='var'){const [D,k]=i.split('|');dep(D).v[+k]=t}else if(kd==='tpl'){const w=c.tpl.find(x=>x.id===i),was=L.tt(w);if(!S.sheet.full)w.title=t;else if(t!==was){w.title=t;w.f=1}const now=L.tt(w);for(const q of S.F.cart)if(q.title===was)q.title=now}else c.depts.find(x=>x.id===i).name=t;store.save();S.sheet=null;toast('नाम बदल गया')}
 draw()});
/* कंप्यूटर पर बिना क्लिक किए भी नंबर दबा सकते हो */
document.addEventListener('keydown',e=>{if(!S.me&&/^\d$/.test(e.key))$('pin')?.focus()});
/* internet से एक साथ कई खबरें आएँ तो स्क्रीन एक ही बार बनती है */
let due=0;addEventListener('data',()=>{if(!due)due=setTimeout(()=>{due=0;draw()},60)});
let today=day(0);setInterval(()=>{if(day(0)!==today){today=day(0);S.F.date=today;purge();tidy();draw()}},60000);

if(cloud){addEventListener('kicked',e=>{stay();S.sheet=null;S.me=null;if(e.detail)wipe(),toast('PIN बदल गया है। नया PIN डालो');else{S.link='net';setTimeout(()=>{if(S.link==='net')connect()},4000)}draw()});connect()}
if(!cloud){const x=here();if(x&&inside(x.me)){S.base=x.me==='owner'||x.me==='manager'?x.me:'team';enter(x.me);back(x)}}
draw();
start(()=>{wire();daily();draw()});
purge();
/* पुराने नोटिफिकेशन 15 दिन बाद हटते हैं */
function tidy(){if(store.demo||cloud)return;const cut=Date.now()-15*864e5,N=store.DB.notes,k=Object.keys(N).filter(i=>N[i].ms<cut);if(k.length){for(const i of k)delete N[i];store.save()}}
tidy();
if(window.claude)window.claude.use?.('downloads').then(x=>{S.dl=x;if(x)draw()}).catch(()=>{});
else S.dl={save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/json'}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}};
