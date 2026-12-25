from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:230]
    def sh():n[0]+=1;g.wait_for_timeout(120);g.screenshot(path=f'/tmp/b{n[0]}.png')
    bx=lambda t:f'main .bxt:has(b:text-is("{t}"))'
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#hb');a('#dc [data-k=tr]');print(R());sh()
    a('.bxa');g.fill('#tadd','गिफ्ट पैकिंग');a('.bxk [data-c="2"]');print('नाम टिका',g.input_value('#tadd'));sh();a('#dc form .p');print(R('#toast'),R('#dc')[:80]);g.fill('#tadd','रिबन लगाना');a('#dc form .p');g.fill('#tadd','रिबन लगाना');a('#dc form .p');print(R('#toast'));a('#dc header button');print('अंदर',R());sh()
    a(bx('रिबन लगाना')+' .bxm');print('काम',R('#dc'));a('#dc [data-a=tadd]');g.fill('#tadd','काटना');a('#dc form .p');a('#dc header button');print('और अंदर',R());a('.bxc [data-id=""]');print(R()[-90:])
    a(bx('गिफ्ट पैकिंग')+' .bxe');sh();a('.bxk [data-c="5"]');g.fill('#tpn','गिफ्ट');a('#dc form .p');print('बदला',g.locator(bx('गिफ्ट')).count(),g.locator(bx('गिफ्ट')+' i').get_attribute('style'))
    a('[data-a=flip]');a(bx('सिल्वर')+' .bxm');print(R());a(bx('पायल')+' .bxm');sh();a('.bxs');print(R('#dc')[:60]);a('#dc header button');a(bx('सिंपल पायल')+' .bxm');g.fill('#tpn','सिंपल नई');a('#dc form .p');print(g.locator(bx('सिंपल नई')).count())
    a('.bxc [data-id=""]');a(bx('गिफ्ट')+' .bxe');a('[data-a=tpdel]');print('हटा',g.locator(bx('गिफ्ट')).count(),R('#toast'));a('#toast [data-a=undo]');print('वापस',g.locator(bx('गिफ्ट')).count());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/b{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('bx.png')
