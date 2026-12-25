from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:260]
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/k{n[0]}.png')
    op=lambda:g.evaluate("!!document.querySelector('#dc .sheet')")
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);P='main .wk:has-text("माइक्रो")'
    a(P+' .phx');print('खाली',R('#dc'),'| बटन',g.locator('#dc .s3').count());sh()
    g.set_input_files('#dc [data-photo=a]','/tmp/b.jpg');g.wait_for_timeout(600);print('पहले',op(),R('#dc'));sh();a('#dc button.fbx');print('फोटो दबाई, खुला?',op())
    a(P+' .phx');g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(600);print('बाद',R('.sure'));a('.sbox .p');print(op(),R('#toast'))
    a('main .wk:has-text("पार्सल") [data-k=f]');print('ज़रूरी',R('#dc'));a('#dc header button')
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);a('main .wk .phx');print('ओनर होम',R('#dc'));sh();a('#dc header button');a('main .wk .gx');print('नाम',R('#dc')[:30]);a('#dc header button')
    a('[data-a=flip]');a('#bn [data-k=tm]');a('main .nb >> nth=1');a('main [data-a=openp]');a('[data-a=dno]');a('main .wk.dn:has-text("माइक्रो") .phx');print('ओनर',R('#dc'));sh();a('#dc button.fbx');print(op());print(er)
    print('--')
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/k{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('ft.png')
