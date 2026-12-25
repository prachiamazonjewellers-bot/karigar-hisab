from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import io,datetime
def run(f):
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for dark in (0,1):
            c=b.new_context(viewport={'width':360,'height':740});g=c.new_page();g.clock.install(time=datetime.datetime(2026,12,25,14,0));g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script("let s=7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;navigator.mediaDevices&&(navigator.mediaDevices.getUserMedia=()=>Promise.reject({name:'x'}))"+(";try{localStorage.setItem('prachi-mode','dark')}catch{}" if dark else ''))
            g.goto('file://'+f)
            def w(ms=120):g.clock.run_for(ms);g.evaluate('0')
            def a(s):g.locator(s).first.click();w()
            def sh(n):w(4500);out[f'{dark}-{n}']=g.screenshot(full_page=True)
            w(400);sh('login');a('[data-a=demo]')
            def pin(q):g.keyboard.type(q);w(400)
            pin('1111');sh('home');a('[data-a=sgo]');sh('sug')
            for k in ['ck','dn','at','hs','tr','pn']:a('#hb') if not g.locator('.dw').count() else 0;sh('drawer') if k=='ck' else 0;a(f'#dc [data-k={k}]');sh(k)
            for k in ['ai','rp','bk','pl']:a('main [data-k=%s]'%k);sh(k);(a('main .ln'),sh('pin'),a('#dc header button')) if k=='pl' else 0;a('#hb')
            a('#hb');a('#dc [data-k=hs]')
            for k in ['n','b','w']:a(f'main [data-k={k}]');sh(k);a('#hb')
            a('main [data-a=hs]');sh('hist');a('#bn [data-k=dl]');sh('dl');a('main [data-a=fdep]');sh('fdep');a('main [data-a=dp]');a('main [data-a=pick]');sh('pick')
            a('#bn [data-k=tm]');sh('tm');a('main .nb >> nth=1');sh('give');a('main [data-a=fmore]');sh('more');a('#bn .plus');w(300);sh('cam');a('[data-a=nosnap]');sh('snap')
            a('#dc header button');a('#bn [data-k=h]');a('main [data-lp]');sh('edit');a('#dc header button');a('header .bell');sh('bell');a('[data-a=msg]');sh('msg');a('#dc header button')
            a('#bn [data-k=h]');a('#hb');a('#dc [data-k=ck]');a('[data-a=redo]');sh('redo');a('#dc header button');a('#bn [data-k=h]');a('#hb');a('[data-a=out]');pin('2222');sh('mgr');a('#hb');a('[data-a=out]');pin('3333');sh('team');a('main .tt');sh('job');a('#dc header button');a('main .ln:has-text("रजिस्टर") .tbx');sh('sure');a('.sbox .s');a('#hb');sh('tdrawer');a('#dc [data-k=hs]');sh('thist');a('#hb');a('#dc [data-k=at]');sh('tatt')
            out[f'{dark}-err']=er
    return out
import sys
A=run('/tmp/old.html');B=run('/home/claude/prachi-staff-task.html');bad=[]
for k in A:
    if k.endswith('err'):print(k,A[k],B[k]);continue
    x,y=[Image.open(io.BytesIO(z[k])).convert('RGB') for z in (A,B)]
    d=None if x.size!=y.size else ImageChops.difference(x,y).point(lambda v:255 if v>12 else 0).getbbox()
    if x.size!=y.size or d:bad.append((k,x.size,y.size,d))
print(len(A),'screens, फर्क:',bad)
