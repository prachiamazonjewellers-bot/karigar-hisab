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
    def pin(x):
        for d in x:g.click(f'.pad [data-k="{d}"]')
        g.wait_for_timeout(400)
    def menu(k):a('[data-a=menu]');a(f'.side [data-a=tab][data-k={k}]')
    H=lambda:g.inner_text('h1');R=lambda q='#dc':g.inner_text(q).replace('\n','|')
    def pin(x):
        for d in x:g.click(f'.pad [data-k="{d}"]')
        g.wait_for_timeout(400)
    from PIL import Image as I_;I_.effect_noise((1600,1200),60).convert('RGB').save('/tmp/a.jpg');I_.new('RGB',(1200,1600),'#c88a3c').save('/tmp/b.jpg')
    open('/tmp/bad.jpg','w').write('x')
    g.goto(U)
    for q in ['1010','1010','2020','2020']:pin(q)
    a('[data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .go');a('.strip .main');g.fill('#cmd','सोनू को पायल गिनो');g.press('#cmd','Enter');g.wait_for_timeout(300)
    a('[data-a=menu]');a('[data-a=out]');pin('3030');a('.tb');sh(1)
    up=lambda k,f:(g.set_input_files(f'[data-photo={k}]',f),g.wait_for_timeout(900))
    up('a','/tmp/bad.jpg');print(R('#toast'));up('a','/tmp/a.jpg');print(g.evaluate('(()=>{const i=document.querySelector(".ph img"),c=getComputedStyle(i),p=getComputedStyle(i.parentElement);return [c.width,c.height,c.aspectRatio,c.margin,p.display,p.gridTemplateColumns,p.gridTemplateRows,p.minHeight,i.naturalWidth,i.naturalHeight]})()'));print(R('#toast'),g.locator('.ph img').count());sh(2)
    up('z','/tmp/b.jpg');print(R('#toast'),R('main'))
    g.reload();g.wait_for_timeout(300);pin('1010');a('[data-a=openp]');a('.tt');g.wait_for_timeout(300);print('owner sees',g.locator('.ph img').count());sh(3)
    print('ls size',g.evaluate("localStorage.getItem('prachi-staff-tasks-v1').length"))
    ageing="""async d=>{const K='prachi-staff-tasks-v1',D=JSON.parse(localStorage[K]);for(const l of Object.values(D.logs)){l.a.t-=d*864e5;l.z.t-=d*864e5}localStorage[K]=JSON.stringify(D);
     const db=await new Promise(r=>{const q=indexedDB.open('prachi-photos',1);q.onsuccess=()=>r(q.result)});const s=db.transaction('p','readwrite').objectStore('p');s.openCursor().onsuccess=e=>{const c=e.target.result;if(c){c.update({...c.value,t:c.value.t-d*864e5});c.continue()}};await new Promise(r=>setTimeout(r,200))}"""
    cnt="""()=>new Promise(r=>{const q=indexedDB.open('prachi-photos',1);q.onsuccess=()=>{const c=q.result.transaction('p').objectStore('p').count();c.onsuccess=()=>r([c.result,/"[az]":/.test(localStorage['prachi-staff-tasks-v1'])])}})"""
    g.evaluate(ageing,6);g.reload();g.wait_for_timeout(500);print('6 din',g.evaluate(cnt));g.evaluate(ageing,1.1);g.reload();g.wait_for_timeout(500);print('7+ din',g.evaluate(cnt))
    pin('1010');a('[data-a=openp]');print('task stays done',g.locator('.tk.kf').count());a('.md[data-a=flip]');a('.tt');sh(4)
    g.set_viewport_size({'width':360,'height':640});print('w',g.evaluate('document.documentElement.scrollWidth'),'ERR',er)
