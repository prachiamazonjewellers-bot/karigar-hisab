from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:420]
    def sh():n[0]+=1;g.wait_for_timeout(120);g.screenshot(path=f'/tmp/k{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);print(R());sh();P='main .wk:has-text("पायल गिनकर")'
    a(P+' [data-k=h]');print('1 दबाया',R('#toast'),g.inner_text(P+' .on'));sh();a(P+' [data-k=f]');print('2 दबाया',R('.sure'));a('.sbox .p');print('हाँ',R('#toast'),R());a('[data-a=dno]');print('खुला',R()[-190:]);
    g.set_input_files('main .wk:has-text("माइक्रो") [data-photo]','/tmp/b.jpg');g.wait_for_timeout(600);print('फोटो',R('#toast'),g.locator('main .wp img').count());sh();a(P+' [data-k=n]');print('वापस',R('#toast'))
    a('main .wk:has-text("पार्सल") [data-k=f]');print('फोटो ज़रूरी',R('#dc')[:200]);sh();a('#dc header button');a('main .wk:has-text("माइक्रो") .wt');print('नाम से खुला',g.locator('.s3').count());a('#dc header button');a('#bn [data-k=hs]');sh()
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);print('ओनर',R());sh();a('[data-a=flip]');a('main .wk');print(R('#dc')[:80]);a('#dc header button');a('#bn [data-k=tm]');a('main .nb >> nth=1');a('main [data-a=openp]');sh();a('#hb');a('#dc [data-k=dn]');print('आज पूरे',R()[:250]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/k{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('wk.png')
