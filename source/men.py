from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    for h in (740,):
        g=b.new_page(viewport={'width':360,'height':h});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
        a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:460]
        def sh():n[0]+=1;g.screenshot(path=f'/tmp/m{n[0]}.png')
        a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);print('होम',R());sh();a('[data-a=sgo]');print('खुला',R('.sug'));sh();a('[data-a=sgo]');print('बंद',R('.sug'))
        a('#bn [data-m]');print('मेन्यू',R('#dc'));sh();x=g.locator('.dw');print(' ऊँचाई',x.evaluate('e=>[e.scrollHeight,innerHeight]'))
        a('#bn [data-k=h]') if 0 else a('#dc [data-a=close]');a('#hb');print(' ☰ भी वही',g.locator('.dw').count())
        for k in ['ck','dn','at','hs','pn']:
            if not g.locator('.dw').count():a('#bn [data-m]')
            a(f'#dc [data-k={k}]');print(k,R()[:150]);
            if k=='dn':sh();a('main .tbx');print(' हटाई',R('#toast'),R()[:120]);a('#toast [data-a=undo]')
        a('#bn [data-m]');a('#dc [data-a=msg]');print('संदेश',R('#dc')[:80]);a('#dc header button');a('#bn [data-m]');print(g.locator('#dc a').get_attribute('href')[:60]);a('#dc [data-k=w][data-a=per]');print('हफ्ता',R()[:60])
        for q in ['2222','3333']:
            a('#hb');a('[data-a=out]');g.keyboard.type(q);g.wait_for_timeout(300);a('#bn [data-m]');print(q,R('#dc'));sh();a('#dc [data-a=close]')
        a('[data-a=flip]');a('#hb');sh();print(g.evaluate('document.documentElement.scrollWidth'))
    print(er);o=Image.new('RGB',(370*n[0],740),'gray');[o.paste(Image.open(f'/tmp/m{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('men.png')
