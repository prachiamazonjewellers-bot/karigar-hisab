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
    R=lambda q='main':g.inner_text(q).replace('\n','|')
    def pin(x):g.keyboard.type(x,delay=20);g.wait_for_timeout(450)
    def menu(k):a('[data-a=menu]');a(f'.side [data-a=tab][data-k={k}]')
    H=lambda:g.inner_text('h1');R=lambda q='#dc':g.inner_text(q).replace('\n','|')
    def pin(x):g.keyboard.type(x,delay=20);g.wait_for_timeout(450)
    M=lambda:R('main')
    g.goto(U);g.wait_for_timeout(300);a('[data-a=demo]');pin('1111');a('.mic');print('phone',R('#dc'),'| focus',g.evaluate('document.activeElement.id'));sh(1)
    g.keyboard.type('राहुल को पायल पैकिंग');g.keyboard.press('Enter');g.wait_for_timeout(300);print(R('#dc'));a('[data-a=pgive]');print(M()[:120])
    a('.strip [data-k=h]');a('main [data-k=sg]');print('sug',M());sh(2);a('[data-a=ptick]');a('.mic');a('.sheet [data-a=close]');print('kept',R('[data-a=pgive]'));a('[data-a=pno]');a('[data-a=ptick]');a('[data-a=pgive]');print(M()[:90])
    m=c.new_page();m.on('pageerror',lambda e:er.append('mic '+str(e)))
    m.add_init_script("""const cb={};window.cb=cb;window.n=0;window.claude={use:async n=>n==='dictation'?{onFinal:f=>cb.f=f,onPartial:f=>cb.p=f,onState:f=>cb.s=f,start:()=>{window.n++;window.act=navigator.userActivation.isActive;if(window.no)return Promise.reject({code:'not_granted'});cb.s({state:'listening'});return Promise.resolve()},stop:async()=>cb.s({state:'idle',reason:'stopped'})}:null}""")
    m.goto(U);m.wait_for_timeout(300);k=lambda s:(m.locator(s).first.click(),m.wait_for_timeout(350));D=lambda:m.inner_text('#dc').replace('\n','|')
    k('[data-a=demo]');m.keyboard.type('1111');m.wait_for_timeout(400);k('.mic');print('auto',m.evaluate('[n,act]'),D());m.evaluate("cb.p({text:'राहुल को'})");m.wait_for_timeout(100);print(D());m.screenshot(path='/home/claude/s3.png')
    m.evaluate("cb.f({text:'राहुल को पायल पैकिंग कल'})");k('.big-mic');print('stop',D());m.wait_for_timeout(300);m.screenshot(path='/home/claude/s4.png');k('.big-mic');print('again',D(),m.evaluate('n'));k('.sheet [data-a=close]');print('closed',m.evaluate('dlg.open'))
    m.evaluate('window.no=1');k('.mic');print('denied',D(),m.evaluate('document.activeElement.id'))
    print('ERR',er)
