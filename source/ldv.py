import http.server,threading,functools,os,json,hashlib
from playwright.sync_api import sync_playwright
os.makedirs('/tmp/rel',exist_ok=True);h=open('/home/claude/cloud/public/app.html').read();open('/tmp/rel/app-9.html','w').write(h);json.dump({'v':'9','file':'app-9.html','sha256':hashlib.sha256(h.encode()).hexdigest()},open('/tmp/rel/version.json','w'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s):s.send_header('Access-Control-Allow-Origin','*');super().end_headers()
for port,d in [(8150,'/home/claude/cloud/public'),(8151,'/tmp/rel')]:
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for w,dd in [(384,2.8),(424,2.547),(320,2.25),(800,2)]:
        c=b.new_context(viewport={'width':w,'height':820},device_scale_factor=dd,is_mobile=True,has_touch=True,screen={'width':w,'height':820});g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/__/firebase/init.json',lambda r:r.fulfill(status=404));g.add_init_script("window.__SRC='http://127.0.0.1:8151/'")
        for k in ('पहली बार','दोबारा'):
            g.goto('http://127.0.0.1:8150/#k=testkey-1234567890ab') if k=='पहली बार' else g.reload();g.wait_for_timeout(1800);print(w,k,'चौड़ाई',g.evaluate('innerWidth'),g.evaluate('window.__appv'),g.inner_text('body').replace('\n','|')[:40])
        c.close()
    print(er)
