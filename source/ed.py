from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/e{n[0]}.png')
    def lp(s):
        e=g.locator(s).first;q=e.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+q['height']/2);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#bn [data-k=dl]');a('main .nb:has-text("सिल्वर")');a('main .nb:has-text("पायल")');sh();X='main .ln:has-text("छँटाई")'
    a(X);lp(X);print('खुला:',R('#dc'),'|',g.input_value('#tpn'));sh();g.fill('#tpn','पायल की छँटाई और सफाई करनी है');a('#dc form .p');print(R('#toast'),'|',g.inner_text(X),'| टिक',g.locator(X).get_attribute('aria-checked'));sh()
    lp('main .ln:has-text("रेट")');a('#dc form .p');print('बिना बदले:',g.inner_text('main .ln:has-text("रेट")'));lp('main .ln:has-text("चेक")');a('[data-a=tpdel]');print('हटाया:',g.locator('main .ln:has-text("चेक")').count(),R('#toast'));a('#toast [data-a=undo]');print('वापस:',g.locator('main .ln:has-text("चेक")').count())
    a('#bn [data-k=dl]');lp('main .nb:has-text("गोल्डन")');print('विभाग:',R('#dc')[:70]);a('#dc header button')
    a('#hb');a('[data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);a('#bn [data-k=dl]');lp('main .nb:has-text("सिल्वर")');print('मैनेजर को खुला?',g.locator('#dc [data-f=tpn]').count(),g.evaluate("getComputedStyle(document.querySelector('main')).userSelect"));print(er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/e{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('ed.png')
