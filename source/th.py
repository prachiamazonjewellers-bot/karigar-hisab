from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w))
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/h{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);a('[data-a=flip]');a('#bn [data-k=dl]');sh();a('main .bxm');sh();a('main .bxm');a('main .bxm');sh();a('[data-a=flip]')
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#hb');a('#dc [data-k=tr]');sh();a('main .bxm');a('main .bxm');sh();a('#hb');a('#dc [data-k=pn]');sh();print(er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/h{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('th.png')
