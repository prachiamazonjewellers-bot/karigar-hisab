from playwright.sync_api import sync_playwright
import json,hashlib
H=open('cloud/public/app.html').read();h2='<!doctype html><p id=ok>नया</p>';sha=hashlib.sha256(h2.encode()).hexdigest()
old=json.dumps({'v':'20260101000000','file':'x','sha256':'x'});new=json.dumps({'v':'20991231000000','file':'app-n.html','sha256':sha})
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,api in (('api ताज़ा',new),('api बंद',None)):
        g=b.new_context().new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:90]));hits=[]
        def R(r):
            u=r.request.url
            if 'api.github.com' in u:hits.append('api');return r.fulfill(body=api,headers={'access-control-allow-origin':'*'}) if api else r.fulfill(status=403,body='{}')
            if 'version.json' in u:hits.append('raw');return r.fulfill(body=old,headers={'access-control-allow-origin':'*'})
            if 'app-n.html' in u:hits.append('file');return r.fulfill(body=h2,headers={'access-control-allow-origin':'*'})
            if u.startswith('http://localhost:9/'):return r.fulfill(body='<script>window.__appv="20261225000000"</script>'+open('st/js/update.js').read().join(['<script type=module>','\nwindow.t=run;window.u=upd;window.k=look</script>']),content_type='text/html')
            return r.abort()
        g.route('**/*',R);g.goto('http://localhost:9/');g.wait_for_timeout(300);g.evaluate("window.caches={open:async()=>({put:async()=>{window.saved=1}})}") if not g.evaluate("!!window.caches") else 0
        print(name,g.evaluate("t()"),g.evaluate("u.st"),hits,er)
