import http.server,threading,functools
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8140),functools.partial(H,directory='/home/claude'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']);er=[];n=[0]
    c=b.new_context(viewport={'width':360,'height':740},permissions=['camera','microphone']);g=c.new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.add_init_script('window.SAY=["पायल पर रेट डालना है और झुमकी को पैक करना है","राहुल को","दुकान की सफाई करनी है"];'+open('mock.js').read());g.goto('http://127.0.0.1:8140/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='#dc':g.inner_text(s).replace('\n','|')[:420]
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'/tmp/c{n[0]}.png')
    I=lambda:g.evaluate("[...document.querySelectorAll('.snc')].map(e=>[e.querySelector('textarea').value,e.querySelector('select').selectedOptions[0].text.trim(),[...e.querySelectorAll('.ch.on')].map(x=>x.innerText)])")
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);a('#bn .plus',900);print('कैमरा',R(),g.evaluate("document.querySelector('#vw').videoWidth"));sh()
    a('[data-a=shot]',120);print('फोटो के बाद',R()[:120]);sh();g.wait_for_timeout(1500);print('काम',I());print(' mic',g.locator('.mic').get_attribute('class'),R()[-60:]);sh()
    def hold(ms=600):q=g.locator('.mic').bounding_box();g.mouse.move(q['x']+25,q['y']+25);g.mouse.down();g.wait_for_timeout(ms);g.mouse.up();g.wait_for_timeout(700)
    hold();print('राहुल को →',I());hold();print('और बोला →',I())
    g.locator('.snc textarea').first.fill('कंदोरा पर रेट डालना है');g.wait_for_timeout(100);g.locator('.snc textarea').first.blur();g.wait_for_timeout(200);print('सुधारा →',I()[0]);g.locator('.snc .ch').nth(2).click();g.wait_for_timeout(200);sh()
    a('[data-a=sngo]',500);print('दिया',R('#toast'),'|',R('main')[:330]);a('main .wk:has-text("कंदोरा")');print('काम खोला',R()[:120],g.locator('.bigp').count());sh();a('#dc header button')
    a('#bn .plus',500);a('[data-a=nosnap]',1500);print('बिना फोटो',I(),R()[-60:]);a('#dc header button',300);print('बंद किया',R('#toast') if g.locator('#toast').is_visible() else '-')
    g.locator('#dc header button').first.click();g.locator('main .wk:has-text("कंदोरा") .phx').first.click();g.wait_for_timeout(300);print('बड़ी',g.locator('#dc .fbg').count());g.screenshot(path='fb.png');g.locator('#dc .fbg').first.click();g.wait_for_timeout(200);print('बंद',g.locator('#dc .sheet').count());g.locator('main .wk:has-text("कंदोरा") .wt').first.click();g.wait_for_timeout(200)
    a('#hb');a('[data-a=out]');g.keyboard.type('4444');g.wait_for_timeout(400);print('पूजा',R('main')[:260]);a('main .wk:has-text("कंदोरा") .wt');print(' फोटो दिखी',g.locator('.bigp').count());sh();print(er)
    g2=b.new_context(viewport={'width':360,'height':740}).new_page();g2.route('**/fonts.googleapis.com/**',lambda r:r.abort());g2.add_init_script("navigator.mediaDevices.getUserMedia=()=>Promise.reject({name:'NotAllowedError'})");g2.goto('http://127.0.0.1:8140/prachi-staff-task.html');g2.wait_for_timeout(400);g2.click('[data-a=demo]');g2.keyboard.type('1111');g2.wait_for_timeout(300);g2.click('#bn .plus');g2.wait_for_timeout(400);print('कैमरा मना',g2.inner_text('#dc').replace('\n','|'));g2.set_input_files('[data-snap]','/tmp/b.jpg');g2.wait_for_timeout(700);print(g2.locator('.shotp img').count())
    o=Image.new('RGB',(370*n[0],740),'gray');[o.paste(Image.open(f'/tmp/c{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('snap.png')
