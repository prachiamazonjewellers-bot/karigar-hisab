from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':760},has_touch=True);g=c.new_page();g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(200));B=lambda:str([round(v,1) for v in g.locator('#bn').bounding_box().values()])
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400)
    g.evaluate("window.bn0=document.getElementById('bn')");pos={B()}
    for k in ['mn','h']:a(f'#bn [data-k={k}]');pos.add(B())
    print('nav',g.locator('#bn button').all_inner_texts());a('#hb');print('tri',g.inner_text('#dc').replace('\n','|'));g.screenshot(path='s1.png');a('#hb') if False else g.locator('#veil').click(position={'x':360,'y':500})
    for k in ['d','w','m']:a('#hb');a(f'.tri [data-k={k}]');print(k,g.inner_text('#ttl'));pos.add(B())
    for k in ['ck','sg','n','b','hs','at','w','pn','s','d','bk','bx']:a('#bn [data-k=mn]');a(f'.menu [data-k={k}]');g.evaluate('scrollTo(0,99999)');pos.add(B())
    for o in ['#hb','.mic']:
        for t in (['mn'] if o=='#hb' else ['h','mn']):a('#bn [data-k=h]');a(o);assert g.evaluate('dlg.open'),o;pos.add(B());a(f'#bn [data-k={t}]');assert not g.evaluate('dlg.open')
    print('positions',pos,'same node',g.evaluate("bn0===document.getElementById('bn')"))
    a('#bn [data-k=mn]');R=g.evaluate("(()=>{const e=[...document.querySelectorAll('.menu .mt')].pop().getBoundingClientRect();return [document.querySelectorAll('.menu .mt').length,e.bottom,document.getElementById('bn').getBoundingClientRect().top]})()");print('menu fits',R);a('#bn [data-k=h]');g.screenshot(path='s4.png')
    a('#bn [data-a=compose]');g.screenshot(path='s2.png');a('#bn [data-k=h]');a('#hb');a('.tri [data-k=d]');a('main .tbx');g.screenshot(path='s3.png');a('#dc header button');print('back closes',not g.evaluate('dlg.open'));a('main .tbx');g.keyboard.press('Escape');print('esc',not g.evaluate('dlg.open'))
    g.set_viewport_size({'width':360,'height':640});a('#bn [data-k=mn]');print('small',g.evaluate("[...document.querySelectorAll('.menu .mt')].pop().getBoundingClientRect().bottom<=document.getElementById('bn').getBoundingClientRect().top"),g.evaluate('document.documentElement.scrollWidth'));a('[data-a=flip]');g.set_viewport_size({'width':390,'height':760});a('#bn [data-a=out]') if False else None;a('#bn [data-k=h]');a('#hb');print('drawer',g.evaluate('JSON.stringify(dlg.getBoundingClientRect())'));a('.tri [data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(400);print('team nav',g.locator('#bn button').all_inner_texts());a('#hb');g.screenshot(path='s2.png')
    print('ERR',er)
o=Image.new('RGB',(1590,760),'gray')
for j in range(4):o.paste(Image.open(f's{j+1}.png').convert('RGB'),(j*400,0))
o.save('n0.png')
