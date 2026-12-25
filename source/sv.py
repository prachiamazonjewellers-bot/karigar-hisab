from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.clock.install(time='2026-12-26T10:00:00');g.goto('file:///home/claude/prachi-staff-task.html');g.clock.run_for(600)
    def a(s,w=250):g.locator(s).first.click();g.clock.run_for(w)
    R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.clock.run_for(200);g.screenshot(path=f'/tmp/s{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('3333');g.clock.run_for(400);print(R('#bn'));a('#bn [data-k=dl]');sh();a('main .bxt >> nth=0'.replace('.bxt','.bxm'));a('main .bxm');sh();T=g.locator('main .bxm b').first.inner_text();a('main .bxm');print(T,'→',R('#toast'));a('main .bxm');print(R('#toast'));sh()
    a('#bn button >> nth=0');print('होम में',T in R());a('#hb');sh();a('#dc [data-k=hs]');print('आज',R()[:420]);print('% दिखा?','%' in R());sh();a('[data-a=hy][data-n="1"]');print('कल',R()[-160:]);sh()
    # एक काम पूरा, एक अधूरा, फिर अगला दिन
    a('#bn button >> nth=0');a('main .wk:has-text("माइक्रो") [data-k=h]');a(f'main .wk:has-text("पायल गिनकर") [data-k=f]');a('.sbox .p');g.clock.run_for(3000);g.clock.fast_forward('24:00:00');g.clock.run_for(65000);print('अगला दिन होम',[e.inner_text().split('\n')[0] for e in g.locator('main .wk').all()],R()[:120])
    a('#hb');a('#dc [data-k=hs]');print('आज',R()[60:420]);sh();a('[data-a=hy][data-n="1"]');print('कल',R()[60:300]);
    a('#bn button >> nth=0');q=g.locator(f'main .wk:has-text("{T}")');print('अपना काम आगे आया',q.count());q.first.locator('[data-k=f]').click();g.clock.run_for(200);a('.sbox .p');print('पूरा करने पर',[e.inner_text().replace('\n',' ') for e in g.locator('.shd').all()]);print(er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/s{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('sv.png')
