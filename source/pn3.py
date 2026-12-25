from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w))
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/p{n[0]}.png')
    hd=lambda:print([(e.inner_text().replace('\n',' ')) for e in g.locator('.shd').all()],g.inner_text('.bkm'))
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);hd();a('main .wk:has-text("माइक्रो") [data-k=h]');hd();sh();a('.pnf .shd');g.evaluate('scrollTo(0,9999)');sh();a('.pnf .wk [data-k=n]');hd();a('main .wk:has-text("माइक्रो") [data-k=f]');a('.sbox .p');hd()
    a('[data-a=flip]');g.evaluate('scrollTo(0,0)');sh();a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('[data-a=flip]');sh();a('#bn [data-k=tm]');sh();a('main .nb >> nth=1');sh();a('main [data-a=openp]');sh();print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/p{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('pn3.png')
