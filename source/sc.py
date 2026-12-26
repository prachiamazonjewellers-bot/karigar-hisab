from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/q{n[0]}.png')
    def give(work,k,rp=0):
        a('#bn [data-k=dl]');a('main .nb');a('main .nb');a(f'main .ln:has-text("{work}")');a('#send .ch:has-text("राहुल"),#send button:has-text("राहुल")')
        if not g.locator('.gs4').count():a('#send button.f')
        if rp:a('.grp')
        if k=='d':sh()
        a(f'[data-a=gsec][data-k={k}]');print(work,k,'→',R('#toast'),'|',R('#ttl'))
    def out(q):
        if not g.locator('#dc .dw').count():a('#hb')
        a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300)
    give('चेक','d');give('गिनती','r');give('लेबल','w');give('फोटो','m',1)
    # बोलकर/लिखकर हफ्ते का: नहीं पूछेगा
    a('#bn [data-k=tm]');a('main .nb >> nth=1');g.fill('#cmd','हफ्ते में रैक साफ करना है');a('#send button.f');a('#send button.f');print('लिखा हफ्ता: पूछा?',g.locator('.gs4').count(),R('#ttl'))
    a('#bn [data-k=h]');a('main .wk .gx');sh();print('बदलो:',R('#dc .seg'));a('#dc .seg [data-k=r]');print('रोज़ चुना',g.locator('#dc .seg .on').first.inner_text());a('#dc .seg [data-k=d]');a('#dc header button');a('#hb');sh()
    out('3333');print('आज:',[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()]);sh();a('#bn [data-k=rj]');print('रोज़:',[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()]);a('#hb');sh();print(R('#dc .d3'))
    for k in('w','m'):
        a('#dc .d3 [data-k='+k+']');print(k,R('#ttl'),[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()]);g.evaluate('history.back()');g.wait_for_timeout(300);print(' back',R('#ttl'),g.locator('#exit').count());a('#hb')
    out('2222');print('मैनेजर',R()[:120]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/q{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('sc.png')
