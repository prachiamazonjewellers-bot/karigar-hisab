from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':700});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:200]
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'/tmp/i{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('5555');g.wait_for_timeout(300);print(R('header'),'पट्टी',R('#bn'));sh();a('.io');print('IN →',R('#toast'),R('header'));sh();a('.io');print('पूछा',R('.sure'));sh();a('.sbox .s');print(R('header'));a('.io');a('.sbox .p');print('OUT →',R('#toast'),R('header'));sh();a('#toast [data-a=undo]');print('वापस',R('header'))
    a('#bn [data-k=hs]');print(R('header'));a('#bn [data-m]');print(R('#dc'));a('#dc [data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);print('मैनेजर',R('header'));a('.io');print(R('#toast'));sh();a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);print('ओनर',R('header'));a('#hb');a('#dc [data-k=at]');print(R('main')[-150:]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],700),'gray');[o.paste(Image.open(f'/tmp/i{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('io.png')
