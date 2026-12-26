from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|');T=lambda:[e.inner_text().split('\n')[0][:28] for e in g.locator('.nrw').all()]
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/d{n[0]}.png')
    def lp(s):
        e=g.locator(s).first;e.scroll_into_view_if_needed();q=e.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+25);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    def out(q):a('#hb');a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300)
    def note(t):lp('main .wk');g.fill('#ntx',t);a('[data-a=nsave]')
    bell=lambda:a('header [data-k=nt]')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);note('डिब्बे खत्म');note('टेप चाहिए');bell();print('स्टाफ',T())
    if T():lp('.nrw');a('.pkd');print(R('#toast'),T());a('#toast [data-a=undo]');print('वापस',T())
    out('1111');bell();sh();print('ओनर',T());lp('.nrw');a('.nrw >> nth=1');sh();print(R('.pkb'));g.evaluate('history.back()');g.wait_for_timeout(300);print('back',g.locator('.pkb').count(),R()[:20])
    lp('.nrw');a('.nrw >> nth=1');a('.pkd');sh();print(R('#toast'),T());a('#bn [data-k=h]');print('घंटी',R('header')[:60]);bell();print(T())
    out('2222');bell();print('मैनेजर को वही दिखे',T());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/d{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('nd.png')
