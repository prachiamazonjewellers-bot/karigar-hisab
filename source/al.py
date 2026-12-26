from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':1500});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    H=lambda:[(e.inner_text(),e.evaluate("e=>e.nextElementSibling.querySelectorAll('.wk').length")) for e in g.locator('main h3').all()]
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/a{n[0]}.png')
    def lp(s):
        q=g.locator(s).first.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+20);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);print(R('.fb'));sh();a('.fb [data-k=a]');print(R('#ttl') if g.locator('#ttl').count() else '',R('.fb'),H());sh()
    for k in ['o','d','n','p']:
        a('.fso');a(f'.sure [data-a=sort][data-k={k}]');print(k,[e.inner_text().split('\n')[0][:14] for e in g.locator('main .wk').all()])
    a('.ftm');print(R('.sbox'));a('[data-a=hwho]:has-text("राहुल")');print('राहुल',R('.fb'),H());sh();a('.ftm');a('[data-a=hwho] >> nth=0')
    lp('main .wk');a('main .wk >> nth=3');print(R('.pkb'));a('.pkd');a('[data-a=pkyes]');print('हटे',R('.fb'),H());a('#toast [data-a=undo]')
    a('main .wk .gx');print('काम खुला',R('#dc')[:40]);g.evaluate('history.back()');g.wait_for_timeout(300);print('back',R('.fb'));g.evaluate('history.back()');g.wait_for_timeout(300);print('back2',R('.fb'))
    a('.fb [data-k=a]');a('main [data-a=openp]');print('टीम पेज',R('.fb'));a('#bn [data-k=h]');a('.fb [data-k=a]');a('#hb');a('[data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);print('मैनेजर',R('.fb'));a('#hb');a('[data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(300);print('स्टाफ',R('.fb'))
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300)
    for w in (360,320):g.set_viewport_size({'width':w,'height':1500});g.wait_for_timeout(200);sh();print(w,g.evaluate("[document.documentElement.scrollWidth,...[...document.querySelectorAll('.fb button')].map(b=>b.scrollWidth-b.clientWidth)]"))
    print(er);o=Image.new('RGB',(434*n[0],1500),'gray');[o.paste(Image.open(f'/tmp/a{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('al.png')
