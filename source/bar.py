from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    for w in (360,412):
        g=b.new_page(viewport={'width':w,'height':740});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script(open('mock.js').read());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500);g.click('[data-a=demo]')
        c=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(200))
        def sh():n[0]+=1;g.screenshot(path=f'/tmp/b{n[0]}.png')
        g.keyboard.type('1111');g.wait_for_timeout(400);sh()
        print(w,{k:g.locator(q).bounding_box() for k,q in [('bar','#bn'),('plus','.plus i'),('mic','.mic')]})
        c('#bn [data-k=tm]');print(g.inner_text('main').replace('\n','|')[:150]);sh();c('main .nb');print(' on:',g.locator('#bn .on').inner_text());c('#bn .plus');sh();c('#bn [data-k=mn]');print(g.inner_text('main').replace('\n','|')[:150]);
        if w==360:c('[data-a=flip]');sh();c('[data-a=flip]')
        q=g.locator('.mic').bounding_box();g.mouse.move(q['x']+25,q['y']+25);g.mouse.down();g.wait_for_timeout(500);r=g.locator('.mic').bounding_box();print(' mic हिला?',r!=q,g.locator('.live').count());sh();g.mouse.up();g.wait_for_timeout(300)
        c('#bn [data-k=h]');c('#hb');c('[data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);c('#bn [data-k=tm]');print('मैनेजर टीम',g.inner_text('main').replace('\n','|')[:200],g.locator('[data-a=person]').count());c('#hb');c('[data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(300);sh() if w==360 else 0;print(g.evaluate('document.documentElement.scrollWidth'))
    print(er);o=Image.new('RGB',(420*n[0],740),'gray');[o.paste(Image.open(f'/tmp/b{i+1}.png').convert('RGB'),(420*i,0)) for i in range(n[0])];o.save('bar.png')
