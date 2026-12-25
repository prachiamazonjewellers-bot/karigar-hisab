from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':360,'height':740});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:420];T=lambda:R('#toast') if g.locator('#toast').is_visible() else '-'
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'/tmp/u{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);print(R());sh()
    P='main .wk:has-text("पायल गिनकर")';a(P+' [data-k=f]');print('पूछा',R('.sure'));sh();a('.sbox .s');print('अभी नहीं →',R()[60:200]);a(P+' [data-k=f]');a('.sbox .p');print('हाँ →',T(),R());sh()
    a('[data-a=dno]');a('main .wk.dn '+'.ln:has-text("पायल गिनकर") [data-k=n]');print('गलती वापस →',T(),R()[60:260])
    a(P+' .wt');a('.s3f');print('पेज से',g.locator('.sure').count(),g.locator('.s3').count());sh();g.mouse.click(20,60);g.wait_for_timeout(200);print(' बाहर दबाया',g.locator('.sure').count(),g.locator('.s3 .on').inner_text());g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(700);print(' फोटो के बाद',g.locator('.sure').count(),R('.pcs'));a('.sbox .s');a('.s3f');a('.sbox .p');print(' →',T(),R()[60:300])
    a('main .wk:has-text("पार्सल") [data-k=f]');print('फोटो ज़रूरी',g.locator('.sure').count(),R('#dc')[:60]);g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(700);a('.sbox .p');print(T(),g.locator('.s3').count())
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#hb');a('#dc [data-k=ck]');print('ओनर जाँच',R()[:200]);a('#bn [data-k=tm]');a('main .nb >> nth=1');a('main [data-a=openp]');print('ओनर मेंबर पेज',R());a('main [data-k=f]');print(' ओनर से पूछा?',g.locator('.sure').count(),T());print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(370*n[0],740),'gray');[o.paste(Image.open(f'/tmp/u{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('sure.png')
