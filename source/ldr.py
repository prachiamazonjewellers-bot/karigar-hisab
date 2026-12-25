import http.server,threading,functools,os,json,hashlib,shutil
from playwright.sync_api import sync_playwright
P='/home/claude/cloud/public';S='/tmp/src';shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
def sv(d,p):threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',p),functools.partial(H,directory=d)).serve_forever,daemon=True).start()
sv(P,8131);sv(S,8132)
base=open(P+'/app.html').read()
def rel(v,bad=False):
    h=base.replace('</head>',f'<script>window.VER="{v}"</script></head>');open(f'{S}/app-{v}.html','w').write(h);json.dump({'v':v,'file':f'app-{v}.html','sha256':'x' if bad else hashlib.sha256(h.encode()).hexdigest()},open(S+'/version.json','w'))
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def pg(c):
        g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());return g
    def ctx():c=b.new_context(viewport={'width':390,'height':800});c.add_init_script("window.__EMU={};window.__SRC='http://127.0.0.1:8132/'");return c
    U='http://127.0.0.1:8131/#k=testkey-1234567890ab';T=lambda g:(g.evaluate('window.VER||"साथ वाली"'),g.inner_text('body').strip().replace('\n','|')[:40],g.evaluate('location.hash')[:6])
    c=ctx();g=pg(c);g.goto(U);g.wait_for_timeout(2500);print('GitHub बंद:',T(g))
    rel('1');g.reload();g.wait_for_timeout(5000);print('v1 आया:',T(g))
    rel('2');g.reload();g.wait_for_timeout(400);print('तुरंत:',T(g));g.wait_for_timeout(4500);print('अपने आप:',T(g))
    rel('3',True);g.reload();g.wait_for_timeout(4000);print('खराब file:',T(g))
    os.remove(S+'/version.json');g.reload();g.wait_for_timeout(2500);print('GitHub गया, पुराना चले:',T(g))
    rel('4');g.goto('http://127.0.0.1:8131/#k=testkey-1234567890ab');g.wait_for_timeout(300);g.reload();g.wait_for_timeout(5000);print('v4:',T(g))
    c2=ctx();g=pg(c2);g.goto(U);g.wait_for_timeout(3500);print('नया phone:',T(g));print('ERR',er)
