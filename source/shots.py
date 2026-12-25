import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(H,directory='/home/claude/st'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':800}).new_page();g.set_default_timeout(5000);er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(420));n=[0]
    def sh():n[0]+=1;g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/s{n[0]}.png')
    def pin(x):g.keyboard.type(x);g.wait_for_timeout(500)
    menu=lambda k:(a('#bn [data-k=mn]'),a(f'main [data-k={k}]'))
    g.goto('http://127.0.0.1:8125/index.html',wait_until='domcontentloaded');g.wait_for_timeout(400);a('[data-a=demo]');sh();pin('1111');sh();a('#bn [data-k=mn]');sh();a('#bn [data-k=h]')
    (a('#hb'),a('.tri [data-k=d]'));sh();a('.tbx');sh();a('.sheet [data-k=h]');a('.tt');sh();a('.sheet [data-a=close]');a('#bn .main');sh();a('[data-a=fs]');a('[data-a=next]');a('[data-a=dp]');a('[data-a=dp]');sh();a('.sheet [data-a=close]')
    menu('ck');sh();menu('hs');a('main [data-a=hs]');sh();a('#hb');a('.mic');sh();a('.sheet [data-a=close]');menu('pn');sh()
    a('[data-a=flip]');menu('b');sh();a('#bn [data-k=h]');sh();a('#bn [data-k=mn]');sh();a('#bn button');a('#hb');a('.tri [data-a=out]');pin('3333');sh()
    g.set_viewport_size({'width':360,'height':700});W=[]
    a('#bn button');a('#hb');a('.tri [data-a=out]');pin('1111')
    for k in ['ck','sg','n','b','hs','at','w','pn','s','d','bk']:menu(k);W.append(g.evaluate('document.documentElement.scrollWidth'))
    print(W,'ERR',er)
