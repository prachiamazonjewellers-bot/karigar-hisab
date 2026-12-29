import sys
from playwright.sync_api import sync_playwright
F=sys.argv[1]
SEED="""async n=>{const s=window.__st,D=s.DB,cfg=s.cfg,S=cfg.staff.map(x=>x.id),dp=cfg.depts.filter(d=>d.p).map(d=>d.id);
const day=k=>{const d=new Date();d.setDate(d.getDate()-k);return d.toLocaleDateString('en-CA')};
const c=document.createElement('canvas');c.width=600;c.height=800;const x=c.getContext('2d');
for(let i=0;i<n;i++){const id='q'+i,old=i>=45,k=old?1+i%20:0,sid=S[i%S.length],o={...Object.values(D.tasks)[0],id,title:'सिल्वर माला '+i+' पर रेट डालना है',sids:[sid],date:day(k),st:{[sid]:old?'f':i%4?'n':'h'},pri:i%3?'':'h',per:i%9==0?'w':'d',rep:false,dept:dp[i%dp.length]};delete o.own;delete o.redo;delete o.due;
 const a=JSON.stringify(Object.keys(Object.values(D.logs)[0]));D.tasks[id]=o;const lid=Object.keys(D.logs)[0];
 if(!old){for(let j=0;j<60;j++){x.fillStyle=`hsl(${Math.random()*360} 60% 60%)`;x.fillRect(Math.random()*600,Math.random()*800,90,90)}await window.__sp('ph'+i,c.toDataURL('image/jpeg',.6),Date.now(),sid);o.pic={[sid]:'ph'+i};o.pt=Date.now()}}
s.rev++;dispatchEvent(new Event('data'))}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-precise-memory-info']);g=b.new_page(viewport={'width':424,'height':900},device_scale_factor=2);g.set_default_timeout(20000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    c=g.context.new_cdp_session(g);c.send('Performance.enable')
    g.goto('file:///home/claude/'+F);g.wait_for_timeout(500);g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(500);g.evaluate(SEED,450);g.wait_for_timeout(1500)
    print('फोटो',g.evaluate("[document.querySelectorAll('main .wk').length,document.querySelectorAll('main .wk img').length,document.querySelector('main .wk img')?.naturalWidth]"))
    c.send('Emulation.setCPUThrottlingRate',{'rate':6})
    M=lambda:{m['name']:m['value'] for m in c.send('Performance.getMetrics')['metrics']}
    g.evaluate("""()=>{window.tk=async s=>{const e=document.querySelector(s);if(!e)return -1;const t=performance.now();e.click();const j=performance.now()-t;await new Promise(r=>requestAnimationFrame(()=>setTimeout(r)));return [Math.round(j),Math.round(performance.now()-t)]}}""")
    for n,s in [('सब','.fb [data-k=a]'),('आज','.fb [data-k=d]'),('विभाग','#bn button:nth-child(2)'),('टीम','#bn [data-k=tm]'),('होम','#bn [data-k=h]'),('मेन्यू','#hb'),('हिसाब','#dc [data-k=hs]'),('होम','#bn [data-k=h]'),('काम','main .wk .gx')]:
        a=M();r=g.evaluate("s=>tk(s)",s);g.wait_for_timeout(900);z=M();print(n,r,'task',round((z['TaskDuration']-a['TaskDuration'])*1000),'nodes',int(z['Nodes']))
    g.evaluate('history.back()');g.wait_for_timeout(500)
    # scroll
    a=M();print('scroll',g.evaluate("""async()=>{const f=[];let l=performance.now();for(let i=0;i<60;i++){scrollBy(0,90);await new Promise(r=>requestAnimationFrame(r));const n=performance.now();f.push(n-l);l=n}f.sort((a,b)=>a-b);return [f[30]|0,f[54]|0,f[59]|0]}"""),'task',round((M()['TaskDuration']-a['TaskDuration'])*1000))
    a=M();g.evaluate("dispatchEvent(new Event('data'))");g.wait_for_timeout(500);print('एक redraw',round((M()['TaskDuration']-a['TaskDuration'])*1000));print(er[:3])
