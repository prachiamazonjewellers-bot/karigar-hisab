from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':360,'height':740});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:420];on=lambda:g.locator('#bn .on').get_attribute('aria-label') or g.locator('#bn .on').inner_text() if g.locator('#bn .on').count() else '-'
    def sh():n[0]+=1;g.wait_for_timeout(60);g.screenshot(path=f'/tmp/n{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);print('पट्टी',R('#bn'));sh()
    a('#bn [data-k=dl]');print('विभाग',on(),R());sh();a('main [data-a=fdep]');print(' अंदर',on(),R()[:200]);a('main [data-a=dp]') if g.locator('main [data-a=dp]').count() else 0
    a('main [data-a=pick]');a('main [data-a=pick] >> nth=1');print(' बिना नाम',R('#send'));sh();a('#send button.f');print('  →',R('#toast') if g.locator('#toast').is_visible() else '-',R('#send')[-40:]);
    print('tab',on());a('#send [data-a=fs] >> nth=1') if g.locator('#send [data-a=fs]').count() else 0;print(' नाम के साथ',R('#send'));sh()
    a('#hb');a('#hb');print(' ‹‹',R()[:40]);a('main [data-a=fdep]');print(' चुने बचे',R('#send')[-60:]);a('#send button.f');print('दिया',R('#toast'),on(),R()[:90])
    a('#bn [data-k=tm]');print('टीम',on(),R());sh();a('main .nb >> nth=1');print(' नाम दबाया',on(),R());sh();a('main [data-a=fdep]');a('#hb');print('  ‹',R()[:30]);a('#hb');print('  ‹',R()[:30]);a('main .nb >> nth=1');a('main [data-a=openp]');print(' बाकी काम',on(),R()[:60])
    a('#bn .plus');a('#dc [data-a=compose]');print('+',R()[:90]);a('#hb');print('☰',R('#dc')[:200]);a('#dc [data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);print('मैनेजर',R('#bn'));a('#bn [data-k=tm]');print(R()[:140]);a('#hb');a('#dc [data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(300);print('टीम मेंबर',R('#bn'));print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(370*n[0],740),'gray');[o.paste(Image.open(f'/tmp/n{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('nb.png')
