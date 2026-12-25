from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import io
def run(b,F,cam):
    c=b.new_context(viewport={'width':360,'height':740},timezone_id='Asia/Kolkata');g=c.new_page();g.set_default_timeout(4000);g.clock.install(time='2026-12-25T15:00:00Z');g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script("let __s=7;Math.random=()=>{__s=(__s*16807)%2147483647;return __s/2147483647}");g.goto('file://'+F);g.clock.run_for(500);O=[]
    def sh(n):g.clock.run_for(5000);g.evaluate('document.activeElement?.blur()');O.append((n,Image.open(io.BytesIO(g.screenshot(full_page=False))).convert('RGB')))
    a=lambda s:(g.locator(s).first.click(),g.clock.run_for(300))
    sh('PIN');a('[data-a=demo]');g.keyboard.type('1111');g.clock.run_for(400)
    for dark in (0,1):
        d='काला ' if dark else ''
        a('#bn [data-k=h]')
        if dark:a('[data-a=flip]')
        sh(d+'होम');a('[data-a=sgo]');sh(d+'सुझाव');a('[data-a=sgo]')
        a('main [data-lp]');sh(d+'काम बदलो');a('#dc header button')
        for k in ['dl','tm']:a(f'#bn [data-k={k}]');sh(d+k)
        a('#bn [data-k=dl]');a('main [data-a=fdep]');a('main [data-a=dp]');a('main [data-a=pick]');sh(d+'टिक');a('#bn [data-k=tm]');a('main .nb >> nth=1');sh(d+'नाम');a('main [data-a=fmore]');sh(d+'और')
        for k in ['ck','dn','at','hs','tr','pn']:
            a('#hb') if g.locator('#hb').get_attribute('data-a')=='tri' else a('#bn [data-k=h]');
            if not g.locator('.dw').count():a('#hb')
            if k=='ck':sh(d+'मेन्यू')
            a(f'#dc [data-k={k}]');sh(d+k)
            if k=='tr':a('main [data-a=tro]');sh(d+'पेड़');a('main .add');sh(d+'जोड़ो');a('#dc header button')
            if k=='pn':
                for q in ['ai','rp','bk','pl']:a(f'main [data-k={q}]');sh(d+q);a('header #hb')
            if k=='hs':
                for q in ['n','b','w']:a(f'main [data-k={q}]');sh(d+q);a('header #hb')
        a('header .bell');sh(d+'घंटी');a('[data-a=msg]');sh(d+'संदेश');a('#dc header button');a('#bn .plus');sh(d+'कैमरा');a('[data-a=nosnap]');sh(d+'बोलो');a('#dc header button')
    a('#bn [data-k=h]');a('#hb');a('[data-a=out]');g.keyboard.type('3333');g.clock.run_for(300)
    for dark in (0,1):
        d='काला ' if dark else ''
        sh(d+'टीम होम');a('main .tt');sh(d+'काम');a('.s3f');sh(d+'पक्का') if g.locator('.sure').count() else 0;a('.sbox .s') if g.locator('.sure').count() else 0;a('#dc header button');a('#hb');a('#dc [data-k=hs]');sh(d+'मेरा हिसाब');a('#hb');a('#dc [data-k=at]');sh(d+'हाज़िरी');a('#bn [data-a=per]')
        if not dark:a('[data-a=flip]')
    c.close();return O
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-ui-for-media-stream']);X=run(b,'/home/claude/prachi-staff-task.html',0);Y=run(b,'/tmp/pur.html',0);bad=0
    for (n,x),(m,y) in zip(X,Y):
        d=ImageChops.difference(x,y).point(lambda v:255 if v>10 else 0).convert('L');k=sum(1 for v in d.getdata() if v)
        if k>40:bad+=1;print('अलग',n,k,d.getbbox());x.save(f'/tmp/d{bad}a.png');y.save(f'/tmp/d{bad}b.png')
    print('पेज',len(X),len(Y),'अलग',bad)
