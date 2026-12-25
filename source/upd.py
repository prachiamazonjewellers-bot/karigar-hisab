import http.server,threading,functools,os,json,hashlib,shutil
from playwright.sync_api import sync_playwright
from PIL import Image
P='/home/claude/cloud/public';S='/tmp/src';shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
def sv(d,p):threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',p),functools.partial(H,directory=d)).serve_forever,daemon=True).start()
sv(P,8131);sv(S,8132);base=open(P+'/app.html').read()
def rel(v,bad=False):
    h=base.replace('</head>',f'<script>window.VER="{v}"</script></head>');open(f'{S}/app-{v}.html','w').write(h);json.dump({'v':v,'file':f'app-{v}.html','sha256':'x' if bad else hashlib.sha256(h.encode()).hexdigest()},open(S+'/version.json','w'))
A,B,C='20261225110000','20261225120000','20261225130000'
with sync_playwright() as p:
    b=p.chromium.launch();er=[];c=b.new_context(viewport={'width':390,'height':760});c.add_init_script("window.__EMU={};window.__SRC='http://127.0.0.1:8132/'");g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    a=lambda s,w=300:(g.locator(s).first.click(),g.wait_for_timeout(w));row=lambda:g.inner_text('.dw .up').replace('\n','|')
    rel(A);g.goto('http://127.0.0.1:8131/#k=testkey-1234567890ab');g.wait_for_timeout(3500)
    for q in ['1010','1010','2020']:g.keyboard.type(q);g.wait_for_timeout(500)
    g.keyboard.type('2020');g.wait_for_selector('#bn',timeout=20000)
    a('main [data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .p',2000)
    a('#hb',1200);print('ओनर:',row());g.screenshot(path='u1.png');a('.dw .up',900);print('दबाया, नया नहीं:',g.inner_text('#toast'))
    a('.dw [data-a=close]');rel(B);a('#hb',1200);print('नया आया:',row());g.screenshot(path='u2.png');a('.dw .up',4500);print('लग गया:',g.evaluate('VER'),g.inner_text('body')[:16],g.evaluate('location.hash')[:4])
    for q,n in [('2020','मैनेजर'),('3030','सोनू')]:
        g.keyboard.type(q);g.wait_for_selector('#bn',timeout=9000);g.wait_for_timeout(500);a('#hb',1000);print(n,row());
        if n=='सोनू':g.screenshot(path='u3.png');rel(C,True);a('.dw .up',1200);print('खराब file:',g.inner_text('#toast').strip(),g.evaluate('VER'));c.set_offline(True);a('.dw .up',900);print('internet बंद:',g.inner_text('#toast').strip());c.set_offline(False)
        else:a('.tri [data-a=out]',900)
    print('ERR',er)
o=Image.new('RGB',(1190,760),'gray')
for i in range(3):o.paste(Image.open(f'u{i+1}.png').convert('RGB'),(400*i,0))
o.save('upd.png')
