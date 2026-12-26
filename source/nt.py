from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/n{n[0]}.png')
    def lp(s):
        e=g.locator(s).first;e.scroll_into_view_if_needed();q=e.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+25);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(250)
    def out(pin):a('#hb');a('[data-a=out]');g.keyboard.type(pin);g.wait_for_timeout(300)
    a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);W='main .wk:has-text("पार्सल")'
    lp(W);print('खुला:',R('#dc')[:90]);a('[data-a=nsave]');print(R('#toast'));g.fill('#ntx','डिब्बे खत्म हो गए, 20 चाहिए');sh();a('[data-a=nsave]');print(R('#toast'),'|',g.inner_text(W).replace('\n','|')[:120]);sh()
    lp(W);g.fill('#ntx','दूसरा नोट');a('#dc header button');lp(W);print('दो नोट',R('#dc .nls'));a('[data-a=ndel]');print(R('#toast'));lp(W) if not g.locator('#dc .sheet').count() else 0;print(R('#dc .nls'));a('#dc header button')
    a(W+' .wt');sh();print('पेज में नोट बटन',g.locator('#dc [data-a=nopen]').count());a('#dc header button')
    out('1111');print('ओनर होम:',g.inner_text('main .wk:has-text("पार्सल")').replace('\n','|'));lp('main .wk:has-text("पार्सल")');a('[data-a=pknote]');g.fill('#ntx','कल मँगा देंगे');sh();a('[data-a=nsave]');a('header .bell',300) if g.locator('header .bell').count() else a('header .hbt');print('घंटी:',R()[:260])
    out('5555');print('अमित को भी:',g.inner_text('main .wk:has-text("पार्सल")').replace('\n','|')[:140]);out('3333');lp(W);print('राहुल:',R('#dc .nls'));sh();print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/n{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('nt.png')
