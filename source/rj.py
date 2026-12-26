from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/r{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);print(R('#bn'));sh();home=[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()];a('#bn [data-k=rj]');rj=[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()];print('होम',home,'| रोज़',rj,'|',R()[:150]);sh()
    a('main .wk [data-k=h]');print([e.inner_text().replace('\n',' ') for e in g.locator('.shd').all()]);a('main .wk [data-k=f]');a('.sbox .p');print([e.inner_text().replace('\n',' ') for e in g.locator('.shd').all()]);a('[data-a=flip]');sh();a('#bn [data-k=dl]');sh();a('#bn button >> nth=0');print('होम',R()[:40]);a('#hb');print(g.locator('#dc .iob').count(),g.locator('#dc [data-k=hs]').count());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/r{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('rj.png')
