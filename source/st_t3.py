import http.server,threading,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(H,directory='/home/claude/st'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800});g=c.new_page();g.set_default_timeout(5000)
    er=[];g.on('pageerror',lambda e:er.append(str(e)));U='http://127.0.0.1:8124/index.html'
    def a(s):g.locator(s).first.click();g.wait_for_timeout(330)
    def sh(n):g.wait_for_timeout(300);g.screenshot(path=f'/home/claude/s{n}.png')
    cur=lambda:g.inner_text('.tabs [aria-pressed=true]')
    R=lambda q='main':g.inner_text(q).replace('\n','|')
    dk=lambda:g.evaluate("document.documentElement.classList.contains('dark')")
    g.goto(U);sh(1);a('.md');print('login dark',dk());a('[data-a=demo]');sh(2);a('.strip [data-k=d]');sh(3);a('.strip .main');sh(4);a('[data-a=fs]');a('[data-a=next]');sh(5);a('[data-a=close]')
    a('.tb');sh(6);a('.sheet [data-k=h]');g.reload();g.wait_for_timeout(300);print('stays',dk())
    a('[data-a=demo]');a('.md');print('light',dk());sh(7);a('[data-a=tab][data-k=m]');print(g.inner_text('.sg [aria-pressed=true]'));a('[data-a=mode][data-k=dark]');sh(8)
    a('[data-a=out]');a('.md');print('off',dk())
    g.set_viewport_size({'width':360,'height':700});print('w',g.evaluate('document.documentElement.scrollWidth'),'ERR',er)
