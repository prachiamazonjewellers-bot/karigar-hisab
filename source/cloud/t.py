import http.server,threading,functools,json,sys
from playwright.sync_api import sync_playwright
from PIL import Image
Image.new('RGB',(900,700),'#c88a3c').save('/tmp/b.jpg')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8126),functools.partial(H,directory='/home/claude/cloud/public'));threading.Thread(target=sv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8126/app.html';K='#k=testkey-1234567890ab'
with sync_playwright() as p:
    b=p.chromium.launch(env={**__import__('os').environ,'NO_PROXY':'127.0.0.1'});er=[]
    class Ph:
        def __init__(s,n,url=U+K,emu='{}'):
            s.n=n;s.c=b.new_context(viewport={'width':390,'height':800},accept_downloads=True);s.g=g=s.c.new_page();g.set_default_timeout(6000)
            g.on('pageerror',lambda e:er.append((n,str(e))));g.on('console',lambda m:m.type in('warning','error') and 'emulator' not in m.text and 'ERR_FAILED' not in m.text and er.append((n,m.text[:300])))
            g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script('window.__EMU='+emu);g.goto(url);g.wait_for_timeout(2500)
        def a(s,q,w=250):s.g.locator(q).first.click();s.g.wait_for_timeout(w)
        def pin(s,x,w=2600):s.g.keyboard.type(x);s.g.wait_for_timeout(w)
        def R(s,q='#root'):return s.g.inner_text(q).replace('\n','|')
        def give(s,i,txt):s.a('#bn [data-k=h]');s.a('#bn [data-a=compose]');s.g.locator('main .nb[data-a=fs]').nth(i).click();s.g.wait_for_timeout(200);s.g.fill('#cmd',txt);s.a('#send button.f');s.a('#send button.f',900)
        def out(s):s.a('#bn button');s.a('#hb');s.a('.tri [data-a=out]',900)
        def boss(s,k):s.a('#bn [data-k=mn]');s.a(f'main [data-a=tab][data-k={k}]')
    print('बिना link:',Ph('x',U).R());print('गलत link (setup से पहले):',Ph('x',U+'#k=wrongwrongwrongwrong').R()[:40])
    o=Ph('ओनर');print('पहली बार:',o.R())
    for q in ['1010','1010']:o.pin(q,500)
    print(o.R()[:60]);o.pin('2020',500);o.pin('2020',6000);print('ओनर अंदर:',o.R())
    o.boss('s')
    for n,q in [('सोनू','3030'),('पूजा','4040')]:o.a('main .p');o.g.fill('#pname',n);o.g.fill('#ppin',q);o.a('#dlg .p',1800)
    print('टीम',o.R('main'));o.give(0,'पायल पर रेट डालना है');o.give(1,'माला की गिनती');o.g.wait_for_timeout(1500)
    s=Ph('सोनू');s.pin('9999');print('गलत PIN:',s.R('#toast'));s.pin('3030');print('सोनू:',s.R())
    q=Ph('पूजा');q.pin('4040');print('पूजा:',q.R());m=Ph('मैनेजर');m.pin('2020');print('मैनेजर:',m.R())
    # live
    o.give(0,'नया काम लाइव');s.g.wait_for_timeout(1200);print('LIVE सोनू:',s.R('main'))
    s.a('main .tbx');s.g.set_input_files('[data-photo=z]','/tmp/b.jpg');s.g.wait_for_timeout(1800);print('सोनू photo',s.R('#toast'))
    o.a('#bn [data-k=h]');print('ओनर home:',o.R('main'));o.boss('ck');o.g.wait_for_timeout(900);print('जाँच',o.R('main'),'img',o.g.locator('.ph img').count());o.a('[data-a=redo]');o.a('[data-a=redogo]',1200);s.a('#bn button');print('दोबारा→सोनू:',s.R('main'))
    # दो लोग एक ही काम पर, और undo से दूसरे का काम न मिटे
    o.a('#bn [data-k=h]');o.a('#bn [data-a=compose]');o.a('main [data-a=fall]');o.g.fill('#cmd','दुकान की सफाई');o.a('#send button.f');o.a('#send button.f',1500)
    for x,k in [(s,'f'),(q,'h')]:x.g.locator('main .ln',has_text='सफाई').locator('.tbx').click();x.g.wait_for_timeout(200);x.a(f'.sheet [data-k={k}]',900)
    s.a('#toast [data-a=undo]',1200);o.a('#bn [data-k=h]');o.a('main [data-a=openp]');print('undo के बाद सोनू:',o.R('main')[-160:]);o.g.locator('.tabs button').nth(2).click();o.g.wait_for_timeout(300);print('पूजा आधा रहे:',o.R('main')[-120:])
    q.boss('at') if False else (q.a('#bn [data-k=mn]'),q.a('main [data-k=at]'),q.a('[data-a=punch]',900));m.boss('at');print('हाज़िरी मैनेजर में:',m.R('main'))
    m.give(0,'मैनेजर वाला काम');o.a('#bn [data-k=h]');print('मैनेजर→ओनर',o.R('main'))
    # PIN बदलना
    o.boss('s');o.a('main [data-a=person]');o.g.fill('#ppin','3131');o.a('#dlg .p',2500);print('PIN बदला, सोनू का फ़ोन:',s.R()[:70],s.R('#toast'));s.pin('3030');print('पुराना PIN',s.R('#toast'));s.pin('3131');print('नया',s.R()[:30])
    o.boss('pn');o.a('main [data-id=owner]');o.g.fill('#ppin','1212');o.a('#dlg .p',4000);o.a('#bn [data-k=h]');print('ओनर PIN बदला, अभी अंदर:',o.R('main')[:60]);o.give(1,'PIN के बाद');q.a('#bn button');print('पूजा को मिला',q.R('main'));o.out();print('out',o.R()[:20]);o.pin('1010');print('पुराना',o.R('#toast'));o.pin('1212',3500);print('नया',o.R('main')[:80])
    # backup
    o.boss('bk')
    with o.g.expect_download() as d:o.g.locator('[data-a=bksave]').click()
    d.value.save_as('/tmp/k.json');D=json.load(open('/tmp/k.json'))['db'];print('backup',{k:len(v) for k,v in D.items()},D['config']['main']['ownerPin'])
    o.g.set_input_files('[data-restore]','/tmp/k.json');o.g.wait_for_timeout(1500);print(o.R('#toast'))
    # मेंबर हटाना
    o.boss('s');o.a('main [data-a=person] >> nth=1');o.a('[data-a=delst]',1500);print('पूजा हटाई, उसका फ़ोन:',q.R()[:40]);q.pin('4040');print(q.R('#toast'))
    o.a('#toast [data-a=undo]',2500) if o.g.locator('#toast [data-a=undo]').is_visible() else print('undo गायब');q.pin('4040',3500);print('वापस ली:',q.R()[:30],o.R('main')[-80:])
    # offline
    s.c.set_offline(True);s.a('main .tbx');s.a('.sheet [data-k=h]',600);print('offline tick',s.R('main')[:90]);s.c.set_offline(False);s.g.wait_for_timeout(6000);o.a('#bn [data-k=h]');o.a('main [data-a=openp]');print('online आते ही ओनर:',o.R('main')[:200])
    print('गलत link:',Ph('x',U+'#k=wrongwrongwrongwrong').R()[:60])
    o.g.screenshot(path='cl.png');print('ERR');[print(' ',e) for e in er]
