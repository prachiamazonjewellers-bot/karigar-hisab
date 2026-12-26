from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|');T=lambda:[e.inner_text().replace('\n','|')[:42] for e in g.locator('main .wk').all()]
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/y{n[0]}.png')
    def out(q):a('#hb');a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300)
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);sh()
    for k in 'drwm':a(f'.fb [data-k={k}]');print(k,R('#ttl'),R('.fb'),T())
    g.evaluate('history.back()');g.wait_for_timeout(300);print('back →',R('#ttl'));g.evaluate('history.back()');g.wait_for_timeout(300);print('back → पूछा',g.locator('#exit').count());a('#exit [data-x=n]')
    a('.fso');sh();print(R('.sbox'));a('[data-a=sort][data-k=o]');print('पुराने',T());out('1111');sh();print('ओनर',R('.fb'),T());a('.fso');a('[data-a=sort][data-k=n]');print('नाम',T());a('.fso');a('[data-a=sort][data-k=d]');print('विभाग',T());a('.fb [data-k=w]');print('हफ्ता',T());sh();a('#bn [data-k=tm]');a('#bn [data-k=h]');print('होम',R('#ttl'),R('.fb .on'))
    a('main .nb >> nth=1') if 0 else None;a('#hb');a('#dc .d3 [data-k=m]');print('सब महीना',R()[:200]);sh();out('2222');print('मैनेजर',R()[:200]);sh();print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/y{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('fl.png')
