from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:200]
    def sh():n[0]+=1;g.wait_for_timeout(100);g.screenshot(path=f'/tmp/v{n[0]}.png')
    def tab(k):
        a('#bn [data-k=h]');a('#hb');a(f'#dc [data-k={k}]')
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);a('[data-a=flip]');tab('pn');sh();g.evaluate('scrollTo(0,9999)');q=g.locator('.swt').first;x=q.get_attribute('aria-checked');q.click();g.wait_for_timeout(200);print('बदला',x,'→',g.locator('.swt').first.get_attribute('aria-checked'));sh();a('[data-a=flip]')
    for k in('tr','ai','rp','bk','pl'):
        tab('pn');a(f'main .mtl[data-k={k}]');print(k,R()[:70])
        if k=='bk':sh()
    tab('pn');a('main .mtl[data-k=nf]');sh();a('main [data-k=np]');print('np',g.get_attribute('main [data-k=np]','aria-checked'));a('main [data-k=nall]');print('सब बंद',g.locator('main .swt:disabled').count());sh();a('main [data-a=msg]');print(R('#dc')[:60]);a('[data-a=mall]');g.fill('#mtxt','जाँच');a('#dc form .p.f');print(R('#toast'));a('main [data-k=nall]');print(g.locator('main .swt:disabled').count())
    tab('pn');a('main .mtl[data-id=owner]');print(R('#dc')[:50]);a('#dc header button');tab('pn');sh();tab('hs');sh();a('main .mtl[data-k=w]');sh();print(g.locator('main a.mtl').first.get_attribute('href')[:40])
    a('#bn [data-k=tm]');e=g.locator('main .nb').nth(1).bounding_box();g.mouse.move(e['x']+20,e['y']+20);g.mouse.down();g.wait_for_timeout(900);g.mouse.up();g.wait_for_timeout(200);sh();a('#dc .mtl[data-k=see]');print(R()[:80]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/v{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('st9.png')
