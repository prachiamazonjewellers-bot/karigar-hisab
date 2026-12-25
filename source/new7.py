from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':360,'height':740});g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=200:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:420];n=[0]
    def T():return R('#toast') if g.locator('#toast').is_visible() else '-'
    def shot():n[0]+=1;g.screenshot(path=f'/tmp/w{n[0]}.png')
    def hold(l):x=l.bounding_box();g.mouse.move(x['x']+90,x['y']+15);g.mouse.down();g.wait_for_timeout(700);g.mouse.up();g.wait_for_timeout(250)
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(500);print('होम',R());shot()
    a('#bn [data-k=mn]');print('मेन्यू',R());shot()
    a('main [data-k=hs]');print('हिसाब',R());shot()
    for k in 'nbw':a(f'main [data-k={k}]');print(' ',k,R()[:70]);a('header #hb');print('   ‹',R()[:12])
    a('#bn [data-k=mn]');a('main [data-k=pn]');print('सेटिंग',R());shot()
    for k in ['d','rp','bk']:a(f'main [data-k={k}]');print(' ',k,R()[:90]);a('header #hb');print('   ‹',R()[:12])
    a('main [data-k=rp]');a('[data-a=newrep]');print('नया रोज़:',g.locator('[data-a=frep]').get_attribute('aria-checked'));a('main [data-a=fs]');shot()
    a('main [data-a=fmore]');g.wait_for_timeout(100);print('और खुला',R());shot();a('main [data-k=w][data-a=fper]');a('[data-a=fph]');a('main [data-a=fmore]');print('और बंद',R()[-170:]);a('main [data-a=fmore]');a('main [data-k=d][data-a=fper]');a('[data-a=fph]')
    g.fill('#cmd','दुकान की सफाई');a('#send button.f');a('#send button.f',300);print('दिया',T(),R());
    a('#bn [data-k=mn]');a('main [data-k=pn]');a('main [data-k=rp]');print('रोज़ के काम',R());a('main .ln');print(' बदलो',R('#dc')[:90]);a('#dc header button')
    a('#bn [data-k=h]');a('main .nb');x=g.locator('main .ln:not(.dn)').first;t=x.locator('b').inner_text();x.locator('.tbx').click();g.wait_for_timeout(200);print('एक टच',t,T());a('#toast [data-a=undo]');hold(g.locator('main .ln:not(.dn)').first);print('दबाकर',R('#dc'));shot();a('#dc [data-a=eper][data-k=w]');a('#dc header button')
    a('#bn [data-k=h]');a('[data-a=out]') if 0 else None
    a('#hb');a('[data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(500);print('टीम',R()[:200]);shot()
    for i in range(g.locator('main .ln').count()):
        l=g.locator('main .ln').nth(i)
        if 'dn' in l.get_attribute('class'):continue
        s=l.inner_text().replace('\n','|');l.locator('.tbx').click();g.wait_for_timeout(250);print('  टिक:',s[:44],'→',T(),'| शीट',R('#dc')[:60]);
        if g.locator('#dc header button').count():a('#dc header button')
    print(' हाज़िरी शीर्षक',R()[:20]);hold(g.locator('main .ln').first);print('टीम दबाकर',R('#dc'));a('#dc [data-a=info]');print(' कारण',R('#dc')[:120]);a('#dc header button')
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(500);print('होम',R());shot();a('main [data-k=ck]');shot();a('[data-a=passall]');print('सब ठीक',T(),R());a('#toast [data-a=undo]');print('वापस',R()[:60])
    a('#bn [data-k=h]');a('main [data-k=manager]');a('#bn [data-k=mn]');print('मैनेजर मेन्यू',R());a('main [data-k=w]');print(R()[:40],g.evaluate('document.documentElement.scrollWidth'));print('ERR',er)
    o=Image.new('RGB',(370*5,750*2),'gray')
    for i in range(min(n[0],10)):o.paste(Image.open(f'/tmp/w{i+1}.png').convert('RGB'),(370*(i%5),750*(i//5)))
    o.save('new7.png')
