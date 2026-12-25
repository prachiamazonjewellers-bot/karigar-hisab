from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':360,'height':640});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[60:420]
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'/tmp/q{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);print('बंद',R());sh();a('main .wk:has-text("पायल गिनकर") [data-k=f]');a('.sbox .p');print('डन',R());a('[data-a=dno]');print('खुला',R());sh();a('.wk.dn [data-k=n]');print('वापस',R('#toast'),R());a('[data-a=dno]');print('बंद',R())
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#bn [data-k=tm]');a('main .nb >> nth=1');a('main [data-a=openp]');print('ओनर',R());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(370*n[0],640),'gray');[o.paste(Image.open(f'/tmp/q{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('dn.png')
