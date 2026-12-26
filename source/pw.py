from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=300:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/w{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);a('#bn [data-k=tm]');a('main .nb >> nth=1');sh();print(R()[-400:]);
    if g.locator('[data-a=fmore]').count():a('[data-a=fmore]',500);sh();print(R()[-500:])
    a('#bn [data-k=h]');a('main .wk .gx');sh();print(R('#dc')[:300]);a('#dc header button');a('#bn [data-k=dl]');a('main .nb');a('main .nb');a('main .ln');sh();print(R('#send') if g.locator('#send').count() else '')
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/w{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('pw.png')
