from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s:g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/i{n[0]}.png')
    st=lambda:print([ (e.inner_text().replace('\n',' '),e.is_disabled()) for e in g.locator('.iob').all()])
    a('[data-a=demo]');g.keyboard.type('2222');g.wait_for_timeout(300);sh();a('#hb');st();sh();a('.iob.in');print(R('#toast'));st();a('#toast [data-a=undo]');g.locator('#dc .sheet').count() or a('#hb');st();a('.iob.in');g.locator('#dc .sheet').count() or a('#hb');sh();a('.iob.out');print(R('.sbox'));sh();a('.sbox .p');g.locator('#dc .sheet').count() or a('#hb');st();a('[data-a=out]')
    g.keyboard.type('3333');g.wait_for_timeout(300);print('ऊपर बटन:',g.locator('header .io,header .iob').count());a('[data-a=flip]');a('#hb');st();sh();a('.iob.out');a('.sbox .p');g.locator('#dc .sheet').count() or a('#hb');st();sh();a('[data-a=out]')
    g.keyboard.type('1111');g.wait_for_timeout(300);a('#hb');print('ओनर',g.locator('.iob').count());a('#dc [data-k=at]');print(R('main')[60:300]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/i{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('io2.png')
