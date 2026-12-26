from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("window.VV=[];Object.defineProperty(navigator,'vibrate',{value:x=>{VV.push(x);return true}})");g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w))
    def V(t):print(t,g.evaluate('VV.splice(0)'))
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/v{n[0]}.png')
    def lp(s):
        q=g.locator(s).first.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+q['height']/2);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);V('शुरू');a('#bn [data-k=dl]') if g.locator('#bn [data-k=dl]').count() else a('#bn button >> nth=1');V('विभाग');a('#bn [data-k=h]');V('होम');lp('main .wk');V('देर तक');a('.pkb button');V('बंद');lp('button.mic');V('माइक');g.mouse.click(5,870);V('खाली जगह')
    if g.locator('#dc .sheet').count():g.evaluate('history.back()');g.wait_for_timeout(300)
    a('#hb');V('मेन्यू');sh();a('#dc .dwv');V('बंद किया');print(g.inner_text('#toast'));sh();a('#dc [data-a=tab]');V('बंद में बटन');lp('button.mic');V('बंद में माइक')
    g.reload();g.wait_for_timeout(400);a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);V('refresh, स्टाफ');a('#hb');print('याद रहा',g.locator('#dc .dwv').get_attribute('aria-checked'));sh();a('#dc .dwv');V('चालू किया');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#hb');a('#dc [data-k=pn]');print(g.inner_text('main')[-170:].replace(chr(10),'|'),g.locator('main .swt').count());g.locator('main [data-a=vib]').scroll_into_view_if_needed();sh();a('main [data-a=vib]');V('सेटिंग से बंद');print(g.locator('main [data-a=vib]').inner_text(),g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/v{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('vb.png')
