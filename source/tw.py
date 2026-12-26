from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|');T=lambda:[e.inner_text().replace('\n','|')[:50] for e in g.locator('main .wk').all()]
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/t{n[0]}.png')
    def out(q):a('#hb');a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300)
    def bk():g.evaluate('history.back()');g.wait_for_timeout(300)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);print(R('.fb'));sh();a('.ftm');print(R('.sbox'));sh();a('[data-a=hwho]:has-text("पूजा")');print(R('.fb'),T());sh();a('.fb [data-k=r]');print('रोज़+पूजा',R('.fb'),T(),R()[90:190]);bk();print('back',R('.fb'),len(T()));bk();print('back',g.locator('#exit').count());a('#exit [data-x=n]')
    a('.ftm');a('[data-a=hwho]:has-text("राहुल")');a('.ftm');a('[data-a=hwho] >> nth=0');print('सब',R('.fb'));a('#hb');a('#dc .d3 [data-k=w]');print('मेन्यू से हफ्ता',R('#ttl'),R('.fb'));sh();out('2222');a('.ftm');print(R('.sbox'));a('[data-a=hwho]:has-text("राहुल")');print('मैनेजर',R('.fb'),T());sh();out('3333');print('स्टाफ',R('.fb'));print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/t{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('tw.png')
