from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':360,'height':740});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=220:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')[:380]
    def sh():n[0]+=1;g.wait_for_timeout(60);g.screenshot(path=f'/tmp/t{n[0]}.png')
    row=lambda t:g.locator('main .tr').filter(has=g.locator(f'b:text-is("{t}")'))
    def add(t):g.fill('#tadd',t);a('#dlg form .p');print('  +',t,'→',R('#toast'),'|',R('#dc')[:110])
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);a('#hb');print('मेन्यू',R('#dc'));a('#dc [data-k=tr]');print(R());sh()
    a('main [data-k=root]');add('गिफ्ट पैकिंग');add('डिब्बा बनाना');add('रिबन लगाना');add('रिबन लगाना');sh();a('#dc header button')
    print('पेड़',R()[-200:]);row('डिब्बा बनाना').locator('.add').click();g.wait_for_timeout(200);print(R('#dc')[:90]);add('कागज काटना');add('गोंद लगाना');a('#dc header button')
    row('कागज काटना').locator('.add').click();g.wait_for_timeout(200);add('नाप लेना');a('#dc header button');g.locator('main .tr').last.scroll_into_view_if_needed();sh();print('पेड़',g.inner_text('main').replace('\n','|')[-230:])
    row('सिल्वर').locator('.tt').click();g.wait_for_timeout(150);row('पायल').locator('.tt').click();g.wait_for_timeout(200);print('सिल्वर',R());g.evaluate('scrollTo(0,150)');sh()
    row('सिंपल पायल').locator('.add').click();g.wait_for_timeout(200);add('अलग करना');a('#dc header button');row('पैकिंग').locator('.add').click();g.wait_for_timeout(200);add('डिब्बा लगाना');a('#toast [data-a=undo]');print('undo',row('पैकिंग').locator('.tw').count());row('पैकिंग').locator('.add').click();g.wait_for_timeout(200);add('डिब्बा लगाना');a('#dc header button')
    row('BS पायल').locator('.tt').click() if row('BS पायल').count() else 0;g.wait_for_timeout(200);print('वैरायटी edit',R('#dc')[:60]);g.fill('#tpn','BS नई पायल');a('#dlg form .p');print(row('BS नई पायल').count())
    a('#bn [data-k=dl]');print('विभाग',R()[-140:]);a('main .nb:text-is("गिफ्ट पैकिंग")');print('गिफ्ट',R());a('main .nb:text-is("डिब्बा बनाना")');print(' अंदर',R());a('main .nb:text-is("कागज काटना")');print('  अंदर',R());a('main [data-a=pick] >> nth=1');sh();a('#send [data-a=fs] >> nth=1');a('#send button.f');print('दिया',R('#toast'))
    a('#bn [data-k=dl]');a('main .nb:text-is("सिल्वर")');a('main .nb:text-is("पायल")');print('पायल',R()[60:]);a('main .nb:text-is("पैकिंग")');print(' पैकिंग',R()[60:200]);a('main [data-a=tadd]');add('टेप लगाना');a('#dc header button');print(R()[60:260])
    print(g.evaluate('document.documentElement.scrollWidth'),er);a('#bn [data-k=h]');a('#hb');a('[data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);a('#hb');print('मैनेजर में लिस्ट',g.locator('#dc [data-k=tr]').count())
    o=Image.new('RGB',(370*n[0],740),'gray');[o.paste(Image.open(f'/tmp/t{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('tree.png')
