/* Firebase से जोड़ने वाला हिस्सा। app पहले की तरह store.DB से पढ़ता है; ये DB को Firestore के साथ मिलाकर रखता है।
   PIN + link की चाबी (#k=...) से login बनता है, इसलिए बिना link के कोई PIN आज़मा भी नहीं सकता। */
import {initializeApp} from 'firebase/app';
import {initializeAuth,inMemoryPersistence,browserLocalPersistence,signInWithEmailAndPassword,createUserWithEmailAndPassword,signOut,connectAuthEmulator} from 'firebase/auth';
import {initializeFirestore,memoryLocalCache,connectFirestoreEmulator,collection,doc,query,where,onSnapshot,getDoc,getDocFromServer,getDocs,getDocsFromServer,setDoc,deleteDoc,updateDoc,writeBatch,deleteField,FieldPath,waitForPendingWrites,limit} from 'firebase/firestore';
const COL=['tasks','logs','att','notes'],MAPS={st:1,redo:1,rd:1,nt:1};
/* config चार हिस्सों में: pub सब पढ़ें, boss ओनर-मैनेजर, priv अपना-अपना, pins सिर्फ ओनर */
const PUB=['staff','depts','tpl','perm'],BOSS=['sug','no','ai','bk'],PRIV=['box','gk'];
let app,app2,auth,auth2,fs,store,key='',me=null,subs=[],base={},cfgBase={},pins=null,chain=Promise.resolve(),got={},months=new Set(),ready=false,left=0;
const eq=(a,b)=>{if(a===b)return true;if(!a||!b||typeof a!=='object'||typeof b!=='object'||Array.isArray(a)!==Array.isArray(b))return false;const k=Object.keys(a).filter(x=>a[x]!==undefined),l=Object.keys(b).filter(x=>b[x]!==undefined);return k.length===l.length&&k.every(x=>eq(a[x],b[x]))};
const strip=o=>JSON.parse(JSON.stringify(o));
const sha=async s=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)))].map(b=>b.toString(16).padStart(2,'0')).join('');
const cred=async pin=>[`p${(await sha(key+':id:'+pin)).slice(0,32)}@prachi-staff.web.app`,await sha(key+':pw:'+pin)];
const ping=()=>dispatchEvent(new Event('data'));
const fail=e=>{console.warn('sync',e?.code||e);store.onfail(e)};
const cut=()=>{/* खुलते ही सिर्फ 21 दिन का data: रोज़ की free सीमा बचती है। पूरा महीना हिसाब खोलने पर आता है। */
 const d=new Date();d.setDate(d.getDate()-21);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const pinsOf=c=>({owner:c.ownerPin||'',manager:c.managerPin||'',...Object.fromEntries((c.staff||[]).map(s=>[s.id,s.pin]))});
const pick=(c,K)=>{const o={};for(const k of K)if(c[k]!==undefined)o[k]=c[k];return o};
const parts=c=>{const P={};if(me.role==='owner')P.pub={...pick(c,PUB),staff:(c.staff||[]).map(({id,name})=>({id,name}))};if(me.role!=='team'){P.boss=pick(c,BOSS);P['priv_'+me.role]=pick(c,PRIV)}return P};
/* o = अभी चालू है: बार-बार वाला, या जो अभी सबने पूरा नहीं किया। पुराने पूरे काम हर बार नहीं मँगाने पड़ते। */
const live=t=>!t.gone&&(!!t.rep||!t.sids.every(s=>t.st?.[s]==='f'));

/* DB में जो बदला सिर्फ वही भेजता है, और उसी खाने को: दो लोग एक साथ बदलें तो एक-दूसरे का नहीं मिटता */
/* ready से पहले कुछ नहीं भेजता, नहीं तो खाली लिस्ट असली data पर चढ़ जाती */
function flush(){if(!me||!ready||store.demo)return;const D=store.DB,big=[],jobs=[];
 for(const c of COL){const B=base[c],N=D[c];
  for(const id in N){let n=N[id],b=B[id];if(n===b)continue;if(c==='tasks'){const o=live(n);if(n.o!==o)n=N[id]={...n,o}}
   if(!b){big.push([doc(fs,c,id),strip(n)]);B[id]=n;continue}
   if(!eq(n,b)){const a=[];for(const k of new Set([...Object.keys(n),...Object.keys(b)])){if(eq(n[k],b[k]))continue;
      if(MAPS[k]&&n[k]&&b[k]){for(const s of new Set([...Object.keys(n[k]),...Object.keys(b[k])]))if(n[k][s]!==b[k][s])a.push(new FieldPath(k,s),n[k][s]===undefined?deleteField():n[k][s])}
      else a.push(new FieldPath(k),n[k]===undefined?deleteField():strip(n[k]))}
    if(a.length)jobs.push(updateDoc(doc(fs,c,id),...a))}
   B[id]=n}
  for(const id in B)if(!(id in N)){big.push([doc(fs,c,id)]);delete B[id]}}
 for(const [k,v] of Object.entries(parts(D.config.main))){const old=cfgBase[k]||{},ch=Object.keys({...v,...old}).filter(x=>!eq(v[x],old[x]));if(!ch.length)continue;
  const w=strip(v);for(const x of ch)if(v[x]===undefined)w[x]=deleteField();cfgBase[k]=strip(v);jobs.push(setDoc(doc(fs,'config',k),pick(w,ch),{mergeFields:ch}))}
 for(let i=0;i<big.length;i+=400){const b=writeBatch(fs);for(const [r,v] of big.slice(i,i+400))v?b.set(r,v):b.delete(r);jobs.push(b.commit())}
 for(const j of jobs){left++;j.catch(fail).finally(()=>left--)}
 if(jobs.length&&!navigator.onLine)store.onfail({code:'offline'});
 if(me.role==='owner'&&pins){const want=pinsOf(D.config.main);if(!eq(want,pins.want)){pins.want=want;chain=chain.then(()=>syncPins(want)).catch(e=>{fail(e);readPins(true)})}}}

/* PIN बदला, नया मेंबर या हटाया मेंबर: login खाता बनाना या बंद करना */
async function account(pin){const [m,p]=await cred(pin);try{const r=await createUserWithEmailAndPassword(auth2,m,p);return r.user.uid}catch(e){if(e.code!=='auth/email-already-in-use')throw e;return (await signInWithEmailAndPassword(auth2,m,p)).user.uid}finally{signOut(auth2).catch(()=>{})}}
async function syncPins(want){const have=pins.pin,uids={...pins.uid},gone=[];let self=null;const b=writeBatch(fs),add=[];
 for(const id of new Set([...Object.keys(want),...Object.keys(have)])){if(want[id]===have[id])continue;if(uids[id])gone.push([id,uids[id]]);delete uids[id];
  if(want[id]){const u=await account(want[id]);uids[id]=u;add.push([u,id==='owner'||id==='manager'?{role:id,sid:id}:{role:'team',sid:id}]);if(id==='owner')self=u}}
 for(const [id,u] of gone)if(!Object.values(uids).includes(u)&&id!=='owner')b.delete(doc(fs,'users',u));
 for(const [u,v] of add)b.set(doc(fs,'users',u),v);
 b.set(doc(fs,'config','pins'),{pin:strip(want),uid:uids});await b.commit();pins.pin=want;pins.uid=uids;
 if(self){const old=gone.find(x=>x[0]==='owner')?.[1];stop();const r=await signInWithEmailAndPassword(auth,...await cred(want.owner));me={role:'owner',sid:'owner',uid:r.user.uid};if(old&&old!==self)await deleteDoc(doc(fs,'users',old));listen()}}
async function readPins(back){const s=await getDoc(doc(fs,'config','pins')),d=s.data()||{pin:{},uid:{}};pins={pin:d.pin,uid:d.uid,want:d.pin};const c=store.cfg;c.ownerPin=d.pin.owner||'x';c.managerPin=d.pin.manager||null;for(const s of c.staff||[])s.pin=d.pin[s.id]||'';if(back){c.staff=c.staff.filter(s=>s.pin);store.rev++;ping()}}

/* सुनना: किसी के भी फ़ोन में बदला तो यहाँ तुरंत दिखे */
const member=new Map();
function take(c,q,s){flush();let n=0;const T=store.DB[c],B=base[c];
 for(const ch of s.docChanges()){const id=ch.doc.id,k=c+'/'+id,m=member.get(k)||new Set();member.set(k,m);
  if(ch.type==='removed'){m.delete(q);if(m.size)continue;if(id in T){delete T[id];delete B[id];n++}continue}
  m.add(q);const d=ch.doc.data();if(eq(d,T[id])){B[id]=T[id];continue}T[id]=B[id]=d;n++}
 if(n){store.rev++;ping()}}
function takeCfg(k,s){flush();const d=s.data();if(!d)return;const c=store.cfg,was=JSON.stringify(cfgBase[k]);
 for(const x of k==='pub'?PUB:k==='boss'?BOSS:PRIV){if(x==='staff')c.staff=(d.staff||[]).map(s=>({...s,pin:pins?.want[s.id]||''}));else if(d[x]===undefined)delete c[x];else c[x]=d[x]}
 cfgBase[k]=strip(d);if(JSON.stringify(d)!==was){store.rev++;ping()}}
const stop=()=>{for(const f of subs)f();subs=[];member.clear()};
const mine=(c,...w)=>{const t=me.role==='team';return query(collection(fs,c),...(!t?[]:c==='tasks'?[where('sids','array-contains',me.sid)]:[where('sid','==',me.sid)]),...w)};
function listen(){const C=cut(),Q=[['tasks',mine('tasks',where('o','==',true))],['tasks',mine('tasks',where('date','>=',C))],['logs',mine('logs',where('date','>=',C))],['att',mine('att',where('date','>=',C))],['notes',query(collection(fs,'notes'),where('to','in',me.role==='team'?[me.sid]:['boss',me.sid]))]];
 const first=[];const once=()=>{let ok,no;first.push(new Promise((a,b)=>{ok=a;no=b}));return[ok,no]};const mineNow=me;
 Q.forEach(([c,q],i)=>{const [ok,no]=once();subs.push(onSnapshot(q,s=>{if(me!==mineNow)return;take(c,i,s);ok()},e=>{no(e);if(me===mineNow)lost(e)}))});
 for(const k of ['pub',...(me.role==='team'?[]:['boss','priv_'+me.role])]){const [ok,no]=once();/* phone में रखी पुरानी copy पर नहीं, server से आई ताज़ा लिस्ट पर ही खुलता है */
  subs.push(onSnapshot(doc(fs,'config',k),{includeMetadataChanges:true},s=>{if(me!==mineNow||(s.metadata.fromCache&&!ready))return;takeCfg(k,s);if(!s.metadata.fromCache)ok()},no))}
 subs.push(onSnapshot(doc(fs,'users',me.uid),{includeMetadataChanges:true},s=>{if(me===mineNow&&!s.exists()&&!s.metadata.fromCache)lost({code:'removed'})},()=>{}));
 return Promise.all(first)}
/* PIN बदल गया या मेंबर हटा दिया: उस फ़ोन पर app अपने आप बाहर */
function lost(e){if(!me)return;console.warn('lost',e?.code);const bad=/removed|permission-denied/.test(e?.code);out(true,!bad);dispatchEvent(new CustomEvent('kicked',{detail:bad}))}
const empty=()=>{const D=store.blank();Object.assign(D.config.main,{ownerPin:'x',managerPin:null,staff:[],depts:[],tpl:[]});return D};
const clean=()=>{store.DB=empty();store.rev++;base=Object.fromEntries(COL.map(c=>[c,{}]));cfgBase={};pins=null;months=new Set();ready=false};
async function out(now,keep){const w=me;stop();me=null;cfgPush=null;state='';clean();if(!w)return;if(!now)await Promise.race([waitForPendingWrites(fs).catch(()=>{}),new Promise(r=>setTimeout(r,4000))]);if(!me&&!keep)await signOut(auth).catch(()=>{})}
const uidOf=()=>'g'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);
const timed=(p,ms)=>Promise.race([p,new Promise((_,no)=>setTimeout(()=>no({code:'timeout'}),ms))]);

/* ---------- phone पर notification: सिर्फ Firebase, कोई अलग server नहीं ----------
   config/push में एक चाबी है जो सिर्फ notification भेज सकती है (setup file बनाती है)। push में हर phone का पता। */
let acc=null,cfgPush=null,myTok='',state='';
const b64=b=>btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
async function oauth(){if(acc&&acc.x>Date.now())return acc.t;const now=Math.floor(Date.now()/1000),e=o=>b64(new TextEncoder().encode(JSON.stringify(o)));
 const h=e({alg:'RS256',typ:'JWT'})+'.'+e({iss:cfgPush.email,scope:'https://www.googleapis.com/auth/firebase.messaging',aud:'https://oauth2.googleapis.com/token',iat:now-60,exp:now+3000});
 const k=await crypto.subtle.importKey('pkcs8',Uint8Array.from(atob(cfgPush.key.replace(/-----[^-]+-----|\s/g,'')),c=>c.charCodeAt(0)),{name:'RSASSA-PKCS1-v1_5',hash:'SHA-256'},false,['sign']);
 const s=b64(await crypto.subtle.sign('RSASSA-PKCS1-v1_5',k,new TextEncoder().encode(h)));
 const r=await fetch('https://oauth2.googleapis.com/token',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&assertion='+h+'.'+s});if(!r.ok)throw{code:'oauth '+r.status};const j=await r.json();acc={t:j.access_token,x:Date.now()+45*6e4};return acc.t}
async function shoot(token,t,b,g){const r=await fetch(`https://fcm.googleapis.com/v1/projects/${app.options.projectId}/messages:send`,{method:'POST',keepalive:true,headers:{Authorization:'Bearer '+await oauth(),'Content-Type':'application/json'},body:JSON.stringify({message:{token,data:{t,b:b.slice(0,300),g},android:{priority:'HIGH',ttl:'86400s',notification:{title:t,body:b.slice(0,300),channel_id:'kaam',tag:g,icon:'ic_note',color:'#007AFF'}}}})});return r.ok?'ok':r.status}
/* किसके phone का क्या पता: 5 मिनट याद रखते हैं, ताकि भेजते समय पूछना न पड़े */
const book=new Map();
async function phones(to){const h=book.get(to);if(h&&Date.now()-h.at<3e5)return h.T;const q=to==='boss'?where('role','==','boss'):where('sid','==',to),T=(await getDocs(query(collection(fs,'push'),q))).docs.map(d=>[d.data().token,d.ref]);if(T.length)book.set(to,{at:Date.now(),T});return T}
const setState=s=>{if(state!==s){state=s;ping()}};
/* पता नई app खुद देती है (link में &n=)। Chrome वाला पुराना रास्ता बंद: वहाँ से आए notification को Chrome spam बताता है। */
let nat='',nok=true;
function readNat(){const h=location.hash,n=/[#&]n=([\w:.%-]{60,})/.exec(h)?.[1];try{if(n){localStorage.setItem('prachi-n',decodeURIComponent(n));localStorage.setItem('prachi-np',/[#&]p=0/.test(h)?'0':'1')}nat=localStorage.getItem('prachi-n')||'';nok=localStorage.getItem('prachi-np')!=='0'}catch{nat=n?decodeURIComponent(n):''}}
async function register(){const w=me;if(!w||!nat)return;myTok=nat;await setDoc(doc(fs,'push',(await sha(nat)).slice(0,40)),{token:nat,sid:w.sid,role:w.role==='team'?'team':'boss',ms:Date.now()});if(me===w)setState(nok?'on':'block')}
/* Chrome वाला पुराना रास्ता बंद करना, ताकि दो बार न आए */
async function dropWeb(){try{const g=await navigator.serviceWorker?.getRegistration('/');if(!g)return;await (await g.pushManager?.getSubscription())?.unsubscribe();await g.unregister()}catch{}}
async function pushInit(){const w=me;cfgPush=null;acc=null;state='';book.clear();readNat();try{const d=(await getDoc(doc(fs,'config','push'))).data();if(!d?.key||me!==w)return;cfgPush=d;if(!nat)setState('no');else await register();dropWeb();oauth().catch(()=>{});if(w.role==='team')phones('boss').catch(()=>{})}catch(e){console.warn('push',e?.code||e)}}

export const cloud={
 push:{get state(){return state},get ready(){return !!cfgPush},
  /* to = मेंबर की id, 'boss' (ओनर+मैनेजर) या 'me' (जाँच) */
  async send(to,t,b,g){if(!cfgPush||!me)return 0;let T=to==='me'?[[myTok]]:await phones(to);const go=T=>Promise.all(T.filter(([k])=>k&&!(to!=='me'&&k===myTok)).map(async([k,ref])=>{const r=await shoot(k,t,b,to==='me'?'test':g||uidOf());if(r==='ok')return 1;if(r===404){book.delete(to);if(ref&&me?.role!=='team')deleteDoc(ref).catch(()=>{})}else console.warn('push',r);return 0}));
   let n=(await go(T)).reduce((a,b)=>a+b,0);/* पुराना पता निकला: नया लाकर एक बार और */if(!n&&to!=='me'&&T.length&&!book.has(to))n=(await go((await phones(to)).filter(x=>!T.some(y=>y[0]===x[0])))).reduce((a,b)=>a+b,0);return n},
  warm(){if(cfgPush)oauth().catch(()=>{})},
  /* जिनके phone का पता है */
  async who(){return new Set((await getDocs(collection(fs,'push'))).docs.map(d=>d.data().sid))}},
 /* 'new' = पहली बार, 'ready' = PIN डालो, 'nokey' = पूरा link चाहिए, 'badkey' = link गलत */
 async start(s){store=s;clean();
  const h=/[#&]k=([\w-]{16,})/.exec(location.hash)?.[1];try{if(h)localStorage.setItem('prachi-key',h);key=h||localStorage.getItem('prachi-key')||''}catch{key=h||''}
  if(!key)return 'nokey';
  if(!app){const E=window.__EMU,cfg=E?{apiKey:'demo',projectId:'demo-prachi'}:await (await fetch('/__/firebase/init.json')).json();app=initializeApp(cfg);app2=initializeApp(cfg,'b');auth=initializeAuth(app,{persistence:browserLocalPersistence});auth2=initializeAuth(app2,{persistence:inMemoryPersistence});
   fs=initializeFirestore(app,{ignoreUndefinedProperties:true,localCache:memoryLocalCache()});
   if(E){connectAuthEmulator(auth,'http://127.0.0.1:9099',{disableWarnings:true});connectAuthEmulator(auth2,'http://127.0.0.1:9099',{disableWarnings:true});connectFirestoreEmulator(fs,'127.0.0.1',8080)}}
  const d=await timed(getDocFromServer(doc(fs,'meta','shop')),15000);if(!d.exists())return 'new';return d.data().proof===await sha(key+':proof')?'ready':'badkey'},
 async login(pin){let r;try{r=await timed(signInWithEmailAndPassword(auth,...await cred(pin)),15000)}catch(e){throw{code:/invalid|not-found|wrong/.test(e.code)?'pin':/too-many/.test(e.code)?'many':'net'}}return this.enter(r.user)},
 /* एक बार PIN डाला तो phone याद रखता है, जब तक खुद लॉगआउट न दबाओ या ओनर PIN न बदले। Internet अटके तो logout नहीं करता। */
 async resume(){await auth.authStateReady();const u=auth.currentUser;return u?this.enter(u,true):null},get signed(){return !!auth?.currentUser},
 async enter(user,keep){const u=await timed(getDocFromServer(doc(fs,'users',user.uid)),15000).catch(()=>{throw{code:'net'}});if(!u.exists()){signOut(auth).catch(()=>{});throw{code:'pin'}}
  clean();me={...u.data(),uid:user.uid};try{await Promise.all([me.role==='owner'&&timed(readPins(),15000),timed(listen(),25000)]);ready=true}catch(e){await out(true,keep);throw{code:'net'}}
  if(me.role!=='team')setTimeout(sweep,4000);setTimeout(pushInit,600);return me.sid},
 /* पहली बार: ओनर का खाता, फिर सारे विभाग और काम की लिस्ट */
 async create(owner,manager){const [m,p]=await cred(owner);let r;try{r=await createUserWithEmailAndPassword(auth,m,p)}catch(e){if(e.code!=='auth/email-already-in-use')throw e;r=await signInWithEmailAndPassword(auth,m,p)}
  const uid=r.user.uid,b=writeBatch(fs);b.set(doc(fs,'users',uid),{role:'owner',sid:'owner'});b.set(doc(fs,'meta','shop'),{owner:uid,proof:await sha(key+':proof')});await b.commit();
  await setDoc(doc(fs,'config','pins'),{pin:{owner},uid:{owner:uid}});const D=store.blank();clean();store.DB=D;Object.assign(D.config.main,{ownerPin:owner,managerPin:manager||null});me={role:'owner',sid:'owner',uid};pins={pin:{owner},uid:{owner:uid},want:{owner}};ready=true;flush();await waitForPendingWrites(fs);await chain;await listen();setTimeout(pushInit,600);return 'owner'},
 flush,out,idle:async()=>{await chain;await waitForPendingWrites(fs)},
 /* पुराने महीने: माँगने पर ही आते हैं */
 async older(ym){if(!me||months.has(ym)||ym!=='all'&&ym+'-01'>=cut())return;months.add(ym);try{for(const c of ['tasks','logs','att']){const s=await getDocs(ym==='all'?mine(c):mine(c,where('date','>=',ym+'-01'),where('date','<=',ym+'-31')));flush();for(const d of s.docs)if(!(d.id in store.DB[c]))store.DB[c][d.id]=base[c][d.id]=d.data()}store.rev++;ping()}catch(e){months.delete(ym);throw e}},
 savePic:(id,u,t,sid)=>setDoc(doc(fs,'photos',id),{u,t,sid:me.role==='team'?me.sid:sid||'boss'}),
 getPic:async id=>(await getDoc(doc(fs,'photos',id))).data()?.u,
 get left(){return left},get role(){return me?.role}
};
/* ओनर या मैनेजर खोले तब: 7 दिन पुरानी फोटो और 15 दिन पुराने नोटिफिकेशन हटाना */
async function sweep(){if(!me||me.role==='team'||store.demo)return;const now=Date.now();
 for(const [c,f,d] of [['photos','t',7],['notes','ms',15]])try{const s=await getDocsFromServer(query(collection(fs,c),where(f,'<',now-d*864e5),limit(300)));if(!s.size)continue;const b=writeBatch(fs);s.forEach(x=>b.delete(x.ref));await b.commit()}catch(e){console.warn('sweep',e?.code)}
 if(!me)return;let n=0;for(const [id,l] of Object.entries(store.DB.logs)){const o={...l};let h=0;for(const k of ['a','z'])if(o[k]&&o[k].t<now-7*864e5){delete o[k];h=1}if(h){store.DB.logs[id]=o;n++}}if(n)store.save()}
