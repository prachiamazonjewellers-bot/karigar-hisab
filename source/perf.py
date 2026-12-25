import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SEED="""()=>{const K='prachi-staff-tasks-v1',D=JSON.parse(localStorage[K]),M=D.config.main;M.staff=[...Array(7)].map((_,i)=>({id:'q'+i,name:'मेंबर'+i,pin:'900'+i}));
const T=['पायल पर रेट डालना है','झुमकी को पैक करना है','माला की गिनती करनी है','पेटी को चेक करना है'],f=n=>{const d=new Date();d.setDate(d.getDate()-n);return d.toLocaleDateString('en-CA')};
for(let i=0;i<1500;i++){const n=Math.floor(i/25),s='q'+i%7,d=f(n);D.tasks['z'+i]={title:T[i%4]+' '+i%60,dept:'',sids:[s],pri:i%2?'h':'n',per:'d',rep:false,date:d,due:'',st:{[s]:n?'f':'n'}};if(n)D.logs['z'+i+'_'+s+'_'+d]={tid:'z'+i,sid:s,date:d,s:'f'}}localStorage[K]=JSON.stringify(D)}"""
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800});g=c.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.abort());er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file://'+f);g.wait_for_timeout(300)
    for q in ['1010','1010','2020','2020']:g.keyboard.type(q);g.wait_for_timeout(500)
    g.evaluate(SEED);g.reload();g.wait_for_timeout(500);g.keyboard.type('1010');g.wait_for_timeout(1500)
    s=c.new_cdp_session(g);s.send('Emulation.setCPUThrottlingRate',{'rate':6})
    def t(name,sel):
        ms=g.evaluate("async s=>{const e=document.querySelector(s);const a=performance.now();e.click();const js=performance.now()-a;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return [Math.round(js),Math.round(performance.now()-a)]}",sel);g.wait_for_timeout(900);print(name,ms)
    g.click('#hb');t('आज','.tri [data-k=d]');t('टिक','main .tbx');t('आधा','.sheet [data-k=h]');t('होम','#bn [data-k=h]');t('मेन्यू','#bn [data-k=mn]');t('बंद','#bn [data-k=h]');t('काम दो','#bn [data-a=compose]')
    print('ERR',er)
