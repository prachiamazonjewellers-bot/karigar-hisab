import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8128),functools.partial(H,directory='/home/claude/cloud/public'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();er=[];c=b.new_context(viewport={'width':390,'height':800},has_touch=True,is_mobile=True);c.add_init_script('window.__EMU={};'+open('/home/claude/mock.js').read());g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.goto('http://127.0.0.1:8128/app.html#k=testkey-1234567890ab');g.wait_for_timeout(1500)
    for q in ['1010','1010','2020','2020']:g.keyboard.type(q);g.wait_for_timeout(600)
    g.wait_for_selector('#bn');a=lambda s,w=300:(g.locator(s).first.tap(),g.wait_for_timeout(w))
    a('main [data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .p',1500)
    s=c.new_cdp_session(g)
    def th(sel,ms=700):
        q=g.locator(sel).first.bounding_box();P=[{'x':q['x']+q['width']/2,'y':q['y']+q['height']/2}];s.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':P});g.wait_for_timeout(ms);P[0]['y']+=6;s.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':P});g.wait_for_timeout(100);h=g.evaluate("document.querySelector('button.mic').classList.contains('on')");s.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(700);return h,g.inner_text('#ttl')[:8],g.evaluate('getSelection().toString()')
    print('उंगली दबी, चालू:',th('.mic'),g.evaluate('LOG'),g.eval_on_selector_all('main textarea','E=>E.map(e=>e.value)'))
    print('फिर से:',th('.mic'),g.evaluate('LOG'),g.locator('main textarea').count())
    g.fill('main textarea >> nth=0','सोनू को झुमकी साफ करनी है');a('main [data-a=eok]',900);g.reload();g.wait_for_timeout(1500);g.keyboard.type('1010');g.wait_for_selector('#bn');g.wait_for_timeout(800);a('main [data-k=bx]');print('बंद करके खोला:',g.inner_text('main').replace('\n','|')[:160],g.eval_on_selector_all('main textarea','E=>E.map(e=>e.value)'));print('ERR',er)
