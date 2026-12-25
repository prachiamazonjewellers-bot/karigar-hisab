from playwright.sync_api import sync_playwright
from PIL import Image
import json
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    for pin,dark in (('1111',1),('3333',0)):
        g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("window.__appv='20261225182810'")
        g.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file') else r.fulfill(body=json.dumps({'v':'20261225182810','file':'x','sha256':'x'}),headers={'access-control-allow-origin':'*'}))
        g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400);g.click('[data-a=demo]');g.keyboard.type(pin);g.wait_for_timeout(300)
        if dark:g.click('[data-a=flip]')
        g.click('#hb');g.wait_for_timeout(200);print(g.evaluate("[...document.querySelectorAll('.dwf button')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(Math.round)+''}).join(' | ')"));n[0]+=1;g.screenshot(path=f'/tmp/u{n[0]}.png')
        g.click('.dwu');g.wait_for_timeout(400);print(g.inner_text('#toast'));n[0]+=1;g.screenshot(path=f'/tmp/u{n[0]}.png');g.click('.dwo');g.wait_for_timeout(300);print('PIN screen',g.locator('main.full').count())
    print(er);o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/u{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('uf.png')
