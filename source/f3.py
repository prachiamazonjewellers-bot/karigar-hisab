from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));T=lambda:g.inner_text('#toast').replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/f{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);P='main .wk:has-text("माइक्रो")'
    a(P+' .phx');sh();a('.f3b.go');print('खाली भेजो:',T());g.set_input_files('#dc [data-photo=a]','/tmp/b.jpg');g.wait_for_timeout(500);print(T());g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(500);print(T(),'पूछा?',g.locator('.sbox').count());sh();a('.fgr button');print('फोटो दबाकर बंद:',g.locator('#dc .sheet').count()==0)
    a(P+' .phx');a('.f3b.go');print('पूछा?',g.locator('.sbox').count());sh();a('.sbox .p');print(T(),g.locator('#dc .sheet').count(),g.locator('main .wk:has-text("माइक्रो")').count());
    a('main .wk:has-text("पार्सल") [data-k=f]');a('.f3b.go');print(T());g.set_input_files('#dc [data-photo=a]','/tmp/b.jpg');g.wait_for_timeout(500);a('.f3b.go');print('ज़रूरी:',T());a('#dc header button')
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('[data-a=flip]');a('main .wk .phx');sh();print('ओनर भेजो:',g.locator('.f3b.go').count());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/f{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('f3.png')
