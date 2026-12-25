# बड़ा data, पुराना महीना, खाली link दोबारा खुलना, मौजूदा phone वाला backup डालना
import http.server,threading,functools,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8127),functools.partial(H,directory='/home/claude/cloud/public'));threading.Thread(target=sv.serve_forever,daemon=True).start()
SEED="""()=>{const K='prachi-staff-tasks-v1',D=JSON.parse(localStorage[K]),M=D.config.main;M.staff=[...Array(7)].map((_,i)=>({id:'q'+i,name:'मेंबर'+i,pin:'900'+i}));
const T=['पायल पर रेट डालना है','झुमकी को पैक करना है','माला की गिनती करनी है'],f=n=>{const d=new Date();d.setDate(d.getDate()-n);return d.toLocaleDateString('en-CA')};
for(let i=0;i<2500;i++){const n=Math.floor(i/21),s='q'+i%7,d=f(n);D.tasks['z'+i]={title:T[i%3]+' '+i%60,dept:'',sids:[s],pri:i%2?'h':'n',per:'d',rep:false,date:d,due:'',st:{[s]:n?'f':'n'}};if(n)D.logs['z'+i+'_'+s+'_'+d]={tid:'z'+i,sid:s,date:d,s:'f'}}return JSON.stringify({app:'prachi-staff',v:1,at:1,db:D})}"""
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300)
    for q in ['1010','1010','2020','2020']:g.keyboard.type(q);g.wait_for_timeout(400)
    open('/tmp/big.json','w').write(g.evaluate(SEED));g.close()
    c=b.new_context(viewport={'width':390,'height':800});g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type in('warning','error') and er.append(m.text[:200]));c.add_init_script('window.__EMU={}');c.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    a=lambda s,w=300:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def T(f,ok):
        import time;t=time.time();f();g.wait_for_selector(ok,timeout=60000);return round(time.time()-t,1)
    g.goto('http://127.0.0.1:8127/app.html#k=testkey-1234567890ab');g.wait_for_timeout(1500)
    for q in ['1010','1010','2020']:g.keyboard.type(q);g.wait_for_timeout(500)
    print('setup',T(lambda:g.keyboard.type('2020'),'#bn'));a('#bn [data-k=mn]');a('main [data-k=bk]');g.set_input_files('[data-restore]','/tmp/big.json');g.wait_for_timeout(9000);print(R('#toast'));a('#bn [data-k=h]');print(R()[:120]);g.wait_for_timeout(9000)
    g2=c.new_page();g2.on('pageerror',lambda e:er.append(str(e)));g2.goto('http://127.0.0.1:8127/app.html');g2.wait_for_timeout(2500);print('बिना # दोबारा खोला:',g2.inner_text('#root')[:20]);g=g2;g.set_default_timeout(8000)
    print('ओनर login',T(lambda:g.keyboard.type('1010'),'#bn'),'s');print(R()[:120]);a('#bn [data-k=mn]');a('main [data-k=hs]')
    for i in range(3):a('main [data-a=hm]',1500);print('महीना',R()[:110])
    c3=b.new_context();c3.add_init_script('window.__EMU={}');g=c3.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('http://127.0.0.1:8127/app.html#k=testkey-1234567890ab');g.wait_for_timeout(2000);print('मेंबर login',T(lambda:g.keyboard.type('9003'),'#bn'),'s',R()[:80])
    print('ERR',er)
