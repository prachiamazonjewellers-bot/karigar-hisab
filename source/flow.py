from playwright.sync_api import sync_playwright
from PIL import Image
import sys
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800},accept_downloads=True);g=c.new_page();g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.add_init_script(open('mock.js').read())
    def hmic(s,ms=600):
        q=g.locator(s).first.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+q['height']/2);g.mouse.down();g.wait_for_timeout(ms);g.mouse.up();g.wait_for_timeout(350)
    T=lambda:g.wait_for_timeout(220);a=lambda s:(g.locator(s).first.click(),T());R=lambda q='main':g.inner_text(q).replace('\n','|');n=[0]
    def sh():n[0]+=1;g.screenshot(path=f'f{n[0]}.png')
    def hold(s):
        q=g.locator(s).first.bounding_box();g.mouse.move(q['x']+40,q['y']+30);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();T()
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400)
    G='#bn [data-a=compose]';a(G);print('gv',R());sh()
    a('main [data-a=gvp]');print('add',R());sh()
    a('[data-a=fmode][data-k=old]');print('old',R()[:300]);a('main [data-a=pick]');sh();a('#hb');print('cart',R()[-200:])
    a('[data-a=fmode][data-k=dp]');a('main [data-a=dp]');a('main [data-a=dp]');a('main [data-a=pick]');sh();a('#hb');a('#hb');a('#hb')
    g.evaluate("window.SAY='माला की गिनती कल, अमित को पेटी चेक'");a('main [data-a=ai]');hmic('.big-mic');print('mic who',R('#dc'),'|T',R('#toast'));sh();a('#dc .send button');print('back',R()[-260:]);sh()
    g.fill('#cmd','ट्रे साफ');T();print('send',R('#send'));a('#send button.f');a('#send button.f');print('gave',R('#toast'),R());assert not g.evaluate('dlg.open')
    a('#bn [data-k=h]');print('home',R()[:200])
    g.evaluate("window.SAY='झुमकी पैकिंग, राहुल को सफाई कल'");hmic('.mic');g.evaluate("window.SAY='पायल पर रेट'");hmic('.big-mic');[a('#dc [data-a=eok]') for _ in range(g.locator('#dc [data-a=eok]').count())];print('ai',R('#dc'));sh()
    a('.sheet [data-a=pwho] >> nth=1');sh();a('.sheet .nch .ch');print('give',R('#dc .send'));a('#dc header button');a('#bn [data-k=mn]');a('main [data-k=bx]');print('bx',R());sh();a('main [data-a=pgive]');print(R('#toast'),R());a('#toast [data-a=undo]');print('undo',R('#ttl'),g.locator('[data-a=bxdel]').count())
    a(G);a('main [data-a=gvp]');a('[data-k=bx][data-a=fmode]');a('main [data-a=pickbx]');print('from box',R('#send'));a('#send button.f');a('#bn [data-k=h]');a(G);print('left',g.locator('main .bdg').all_inner_texts())
    hold('main [data-lp]');print('hold',R('#dc'));sh();a('[data-k=multi]');a('main .nts .mt >> nth=1');print('multi',R());sh();a('main .send button');print(R('#ttl'));a('#bn [data-k=h]')
    hold('main [data-lp]');print('hold home',g.evaluate('dlg.open'));a('[data-a=opt][data-k=hs]');print(R('#ttl'))
    a('#hb') ;a('#bn [data-k=h]')
    # every sheet full page and bar reachable
    a('main .lg .ln');a('main .tbx');sh();print('sheet rect',g.evaluate('JSON.stringify(dlg.getBoundingClientRect())'));a('#dc header button');a('main .tt');sh();a('#dc header button');a('[data-a=flip]');a('#bn [data-k=h]');a(G);sh();a('main [data-a=gvp]');sh()
    for w,h in [(360,640),(360,740)]:
        g.set_viewport_size({'width':w,'height':h})
        for q in ['#bn [data-k=h]',G,'main [data-a=gvp]']:a(q);print(w,h,g.evaluate('document.documentElement.scrollWidth'))
    print('ERR',er)
N=n[0];o=Image.new('RGB',(400*((N+1)//2),1620),'gray')
for i in range(N):o.paste(Image.open(f'f{i+1}.png').convert('RGB'),((i%((N+1)//2))*400,810*(i//((N+1)//2))))
o.save('flow.png')
