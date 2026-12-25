import http.server,threading,functools,json,urllib.request,base64,subprocess
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8129),functools.partial(H,directory='/home/claude/cloud/public'));threading.Thread(target=sv.serve_forever,daemon=True).start()
def seed():
    r=urllib.request.Request('http://127.0.0.1:8080/v1/projects/demo-prachi/databases/(default)/documents/config/push',method='PATCH',headers={'Authorization':'Bearer owner','Content-Type':'application/json'},data=json.dumps({'fields':{'email':{'stringValue':'push@x.iam'},'key':{'stringValue':open('/tmp/k.pem').read()}}}).encode());urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r).read()
U='http://127.0.0.1:8129/app.html#k=testkey-1234567890ab';SENT=[];J=[]
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def phone(n,perm=True):
        c=b.new_context(viewport={'width':390,'height':800});perm and c.grant_permissions(['notifications'],origin='http://127.0.0.1:8129');c.add_init_script(f"window.__EMU={{}};window.__TOK='tok-{n}';"+("Object.defineProperty(Notification,'permission',{get:()=>'granted'});" if perm else "Object.defineProperty(Notification,'permission',{get:()=>window.PP||'default'});Notification.requestPermission=async()=>window.PP='granted';"));g=c.new_page();g.set_default_timeout(6000);g.on('pageerror',lambda e:er.append((n,str(e))));g.on('console',lambda m:'push' in m.text and er.append((n,m.text)))
        g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        def tok(r):J.append(r.request.post_data);r.fulfill(json={'access_token':'AT'},headers={'access-control-allow-origin':'*'})
        def fcm(r):
            d=json.loads(r.request.post_data)['message'];SENT.append((n,d['token'],d['data']['t'],d['data']['b']));r.fulfill(status=404 if d['token']=='tok-dead' else 200,json={},headers={'access-control-allow-origin':'*'})
        c.route('https://oauth2.googleapis.com/token',tok);c.route('https://fcm.googleapis.com/**',fcm);g.goto(U);g.wait_for_timeout(1800);return g
    def a(g,s,w=300):g.locator(s).first.click();g.wait_for_timeout(w)
    def pin(g,q):g.keyboard.type(q);g.wait_for_selector('#bn',timeout=15000);g.wait_for_timeout(2200)
    R=lambda g,s='main':g.inner_text(s).replace('\n','|')
    o=phone('owner')
    for q in ['1010','1010','2020']:o.keyboard.type(q);o.wait_for_timeout(500)
    pin(o,'2020');print('चाबी से पहले बटन नहीं:','नोटिफिकेशन चालू' in R(o))
    for n,q in [('सोनू','3030'),('पूजा','4040')]:
        o.keyboard.press('Escape');a(o,'#bn [data-k=mn]');a(o,'main [data-k=s]');a(o,'main .p');o.fill('#pname',n);o.fill('#ppin',q);a(o,'#dlg .p',1800)
    seed();o.reload();o.wait_for_timeout(1800);pin(o,'1010')
    s=phone('sonu');pin(s,'3030');q=phone('pooja',False);pin(q,'4040');print('पूजा, पहले पूछे:',R(q)[:90]);q.screenshot(path='p0.png');a(q,'[data-a=nask]',900);print('Allow के बाद:',R(q,'#toast'),'नोटिफिकेशन चालू' in R(q))
    def give(i,t):a(o,'#bn [data-k=h]');a(o,'#bn [data-a=compose]');o.locator('main .nb[data-a=fs]').nth(i).click();o.wait_for_timeout(200);o.fill('#cmd',t);a(o,'#send button.f');a(o,'#send button.f',400)
    give(0,'पायल पर रेट डालना है');o.wait_for_timeout(5500);print('नया काम →',SENT);SENT.clear()
    give(0,'गलती से');a(o,'#toast [data-a=undo]');o.wait_for_timeout(5500);print('वापस लिया →',SENT)
    a(s,'#bn button');a(s,'main .tbx');a(s,'.sheet [data-k=f]');s.wait_for_timeout(5500);print('पूरा किया →',SENT);SENT.clear()
    a(o,'header .bell');print('घंटी page:',R(o)[:150]);o.screenshot(path='p1.png');a(o,'[data-a=ntest]',800);print('जाँच →',SENT,R(o,'#toast'));SENT.clear()
    a(o,'[data-a=msg]');a(o,'[data-a=mall]');o.fill('#mtxt','सब 5 बजे दुकान पर आ जाओ');o.screenshot(path='p2.png');a(o,'#dc .p');o.wait_for_timeout(5500);print('संदेश →',SENT,'| सोनू की घंटी:',R(s,'.bell'));SENT.clear()
    a(o,'header .bell');a(o,'[data-a=msg]');a(o,'#dc .p');print('बिना नाम:',R(o,'#toast'));a(o,'#dc header button')
    a(s,'header .bell');print('सोनू bell:',R(s)[:190]);s.screenshot(path='p3.png')
    # जल्दी से app छुपाई तो तुरंत जाए
    give(0,'छुपाते ही');o.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");o.wait_for_timeout(900);print('app छुपाई →',SENT)
    h,m,sg=[x for x in J[0].split('assertion=')[1].split('.')];pad=lambda x:base64.urlsafe_b64decode(x+'='*(-len(x)%4));open('/tmp/d','w').write(h+'.'+m);open('/tmp/s','wb').write(pad(sg));print('हस्ताक्षर:',subprocess.run(['openssl','dgst','-sha256','-verify','/tmp/p.pem','-signature','/tmp/s','/tmp/d'],capture_output=True,text=True).stdout.strip(),json.loads(pad(m)))
    # service worker असल में notification दिखाता है
    print('SW:',s.evaluate("navigator.serviceWorker.ready.then(r=>r.active.scriptURL.split('/').pop())"));cdp=s.context.new_cdp_session(s);ids=[];cdp.on('ServiceWorker.workerRegistrationUpdated',lambda e:ids.extend(e['registrations']));cdp.send('ServiceWorker.enable');s.wait_for_timeout(500);cdp.send('ServiceWorker.deliverPushMessage',{'origin':'http://127.0.0.1:8129','registrationId':ids[0]['registrationId'],'data':json.dumps({'data':{'t':'ओनर का संदेश','b':'सब 5 बजे आओ'}})});s.wait_for_timeout(900);print('दिखा (test browser में अनुमति न हो तो खाली):',s.evaluate("navigator.serviceWorker.ready.then(r=>r.getNotifications()).then(n=>n.map(x=>[x.title,x.body]))"))
    print('ERR',er)
from PIL import Image
o=Image.new('RGB',(1190,800),'gray')
for i in range(3):o.paste(Image.open(f'p{i+1}.png').convert('RGB'),(400*i,0))
o.save('push.png')
