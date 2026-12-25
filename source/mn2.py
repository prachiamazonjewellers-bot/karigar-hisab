from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/m{n[0]}.png')
    for pin,dark in (('3333',1),('2222',0),('1111',1)):
        g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
        g.click('[data-a=demo]');g.keyboard.type(pin);g.wait_for_timeout(300)
        if dark:g.click('[data-a=flip]')
        g.click('#hb');sh();print(pin,g.evaluate("[...document.querySelectorAll('#dc .ln,#dc .hbt')].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.width)+'x'+Math.round(r.height)}).join(' ')"));g.locator('#dc [data-a=close]').first.click();g.wait_for_timeout(200)
        if pin!='1111':sh()
        0;ks=g.evaluate("(()=>{document.querySelector('#hb').click();return 0})()");g.wait_for_timeout(200);K=g.evaluate("[...document.querySelectorAll('#dc [data-a=tab]')].map(e=>e.dataset.k)")
        g.locator('#dc [data-a=close]').first.click()
        for k in K[:1]:
            g.click('#hb');g.wait_for_timeout(120);g.click(f'#dc [data-k={k}]');g.wait_for_timeout(150)
            if pin=='1111' or k in('ck','n'):sh()
    print(n[0],er);o=Image.new('RGB',(326*n[0],675),'gray');[o.paste(Image.open(f'/tmp/m{i+1}.png').convert('RGB').resize((318,675)),(326*i,0)) for i in range(n[0])];o.save('mn.png')
