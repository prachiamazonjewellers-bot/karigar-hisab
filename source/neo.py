from playwright.sync_api import sync_playwright
from PIL import Image
Image.new('RGB',(900,700),'#c88a3c').save('/tmp/b.jpg')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':800}).new_page();g.set_default_timeout(3500);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script(open('mock.js').read())
    a=lambda s,w=200:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda q='main':g.inner_text(q).replace('\n','|');n=[0]
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'v{n[0]}.png')
    def pin(q):g.keyboard.type(q);g.wait_for_timeout(350)
    def hold(ms=500):q=g.locator('.mic').bounding_box();g.mouse.move(q['x']+35,q['y']+35);g.mouse.down();g.wait_for_timeout(ms);g.mouse.up();g.wait_for_timeout(300)
    def out():a('#bn button');a('#hb');a('.tri [data-a=out]');
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);a('[data-a=demo]');pin('1111');print('होम',R());sh()
    a('#bn [data-a=compose]');print('काम जोड़ो',R()[:330]);sh()
    a('main .nb >> text=राहुल जी');a('main .nb >> text=पूजा जी');a('main .nb.d >> nth=0');print('विभाग',R('#ttl'),R()[60:200]);a('main .nb.d');a('main [data-a=pick]');a('main [data-a=pick] >> nth=2');sh();a('#hb');print('पीछे',R('#ttl'));a('#hb');print('वापस',R('#ttl'),R('#send'));sh();a('#send button.f');print('दिया',R('#toast'),R()[:150])
    a('#bn [data-k=h]');a('#bn [data-a=compose]');g.fill('#cmd','ट्रे साफ करना');a('#send button.f');print('बिना नाम',R('#send'));a('#send button.f');print(R('#toast'),R()[:120])
    a('#bn [data-a=compose]');a('[data-k=old]');print('पुराने',R()[:120]);a('#hb');a('[data-a=fmode][data-k=bx]');a('[data-a=pickbx]');a('#hb');a('[data-a=fall]');print('सबको',R('#send'));a('#send button.f');print(R('#toast'))
    # विभाग वाला page
    a('#bn [data-k=mn]');a('main [data-k=d]');sh();a('main .nb.d');a('main .nb.d');print('अंदर',R()[:170]);sh();N=lambda:g.locator('main [data-a=tp][data-k=tpl]').all_inner_texts()
    t0=N();a('main [data-a=tp][data-k=tpl]');sh();a('[data-a=tpmv][data-n="1"]');a('#dc header button');t1=N();print('नीचे किया',t0[:2],t1[:2]);a('main [data-a=tp][data-k=tpl]');g.fill('#tpn','नया नाम');a('#dc .p');print('नाम',N()[0]);a('main [data-a=tp][data-k=tpl]');a('[data-a=tpdel]');print('हटा',len(t0),len(N()));a('#toast [data-a=undo]');print('वापस',len(N()))
    a('[data-a=nk][data-k=var]');g.fill('#newx','लाल');a('main form .p');print('वैरायटी जुड़ी','लाल' in R());a('[data-a=nk][data-k=dep]');g.fill('#newx','अंदर वाला');a('main form .p');print('विभाग जुड़ा','अंदर वाला' in R());a('main .nb.d >> text=अंदर वाला');a('main .lk[data-a=tp]');a('[data-a=tpdel]');print('विभाग हटा',R('#ttl'),'अंदर वाला' in R())
    # टीम
    out();pin('3333');print('टीम',R(),g.locator('#bn button').count());sh()
    g.evaluate("SAY=['काउंटर साफ कर रहा हूँ']");hold();print('बोला',R('#dc')[:90],g.input_value('#owt'));g.set_input_files('#dc [data-own=a]','/tmp/b.jpg');g.wait_for_timeout(500);sh();a('[data-a=ownsv][data-k=n]');print('चल रहा',R('#toast'),R()[:230]);sh()
    q=g.locator('main .ln',has_text='काउंटर');q.locator('.tbx').click();g.wait_for_timeout(200);print('पहले की फोटो',g.locator('#dc .ph img').count());g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(700);print('बाद की',R('#toast'),g.locator('main .ln.dn').all_inner_texts())
    g.set_input_files('.cam input','/tmp/b.jpg');g.wait_for_timeout(500);print('कैमरा',R('#dc')[:60],g.locator('#dc .ph img').count());g.fill('#owt','पेटी जमाई');a('[data-a=ownsv][data-k=f]');print(R('#toast'))
    g.set_input_files('.cam input','/tmp/b.jpg');g.wait_for_timeout(500);a('#dc header button');print('बंद किया तो भी बचा',R('#toast'),'अपना काम' in R())
    out();pin('1111');a('main [data-k=ck]');print('ओनर जाँच',R()[:260],g.locator('.ph img').count());sh();a('[data-a=pass]');a('[data-a=redo]');a('[data-a=redogo]');a('#bn [data-k=h]');a('main .nb');print('राहुल',R()[:330]);a('main .ln:has-text("काउंटर") .tt');print('edit',R('#dc')[:120]);a('[data-a=deltask]');print('हटा','काउंटर' in R())
    a('#bn [data-k=mn]');a('main [data-k=hs]');print('हिसाब',R()[:110])
    for w,h in [(360,640)]:
        g.set_viewport_size({'width':w,'height':h})
        for q in ['#bn [data-k=h]','#bn [data-a=compose]','#bn [data-k=mn]']:a(q);print(g.evaluate('document.documentElement.scrollWidth'),end=' ')
        out();pin('3333');print(g.evaluate('document.documentElement.scrollWidth'),[round(g.locator(s).bounding_box()['x']) for s in ['#bn','.cam','.mic']])
    print('ERR',er)
k=(n[0]+1)//2;o=Image.new('RGB',(400*k,1610),'gray')
for i in range(n[0]):o.paste(Image.open(f'v{i+1}.png').convert('RGB'),((i%k)*400,(i//k)*810))
o.save('neo.png')
