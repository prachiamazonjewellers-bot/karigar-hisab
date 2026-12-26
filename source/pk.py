from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|');T=lambda:[e.inner_text().split('\n')[0][:22] for e in g.locator('main .wk').all()]
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/x{n[0]}.png')
    def lp(s):
        e=g.locator(s).first;e.scroll_into_view_if_needed();q=e.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+25);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    def out(q):a('#hb');a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);print(T());lp('main .wk');print(R('.pkb'));sh();a('main .wk >> nth=1');a('main .wk >> nth=2');print(R('.pkb'));a('main .wk >> nth=2');print('एक हटाया चुनने से',R('.pkb'));a('main .wk >> nth=2');sh()
    a('.pkd');print(R('.sbox'));sh();a('[data-a=sureno]');print('अभी नहीं',R('.pkb'));g.evaluate('history.back()');g.wait_for_timeout(300);print('back',g.locator('.pkb').count(),T())
    lp('main .wk');a('[data-a=pknote]');print('नोट',R('#dc')[:50]);a('#dc header button')
    lp('main .wk');a('main .wk >> nth=1');a('main .wk >> nth=2');a('.pkd');a('[data-a=pkyes]');print('हटे',T(),R('#toast'));a('#toast [data-a=undo]');print('वापस',len(T()));lp('main .wk');a('main .wk >> nth=1');a('.pkd');a('[data-a=pkyes]');print(T())
    a('.fb [data-k=r]');lp('main .wk');a('.pkd');a('[data-a=pkyes]');print('रोज़',T(),R('.fb'));a('#hb');a('#dc .d3 [data-k=w]');print('हफ्ता',len(T()));lp('main .wk');print('एक काम दो लोगों को:',g.locator('.pks').count(),R('.pkb'));a('.pkd');a('[data-a=pkyes]');print(len(T()));a('#hb');a('#dc [data-k=dn]');print('पूरे',T());lp('main .wk');a('.pkd');a('[data-a=pkyes]');print(len(T()))
    out('3333');print('राहुल',R('.fb'),T());lp('main .wk') if T() else 0;print('स्टाफ में चुनना?',g.locator('.pkb').count(),R('#dc')[:20] if g.locator('#dc .sheet').count() else '');print(er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/x{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('pk.png')
