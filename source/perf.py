import sys,json
from playwright.sync_api import sync_playwright
F=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':740},device_scale_factor=2);g=c.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    s=c.new_cdp_session(g);s.send('Emulation.setCPUThrottlingRate',{'rate':6});s.send('Performance.enable')
    M=lambda:{m['name']:m['value'] for m in s.send('Performance.getMetrics')['metrics']}
    g.goto('file://'+F);g.wait_for_timeout(1500);m=M();print('खुलना: script %.0f ms, style %.0f, layout %.0f'%(m['ScriptDuration']*1e3,m['RecalcStyleDuration']*1e3,m['LayoutDuration']*1e3))
    g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(800)
    # भरी हुई दुकान: 7 लोग, 250 काम
    def T(name,sel,n=1):
        g.wait_for_timeout(250);a=M()
        t=g.evaluate("""async s=>{const e=document.querySelector(s);if(!e)return -1;const t=performance.now();e.click();document.body.offsetHeight;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()-t}""",sel);g.wait_for_timeout(120);d=M()
        print('%-14s %4.0f ms | js %3.0f style %3.0f layout %3.0f | nodes %d'%(name,t,(d['ScriptDuration']-a['ScriptDuration'])*1e3,(d['RecalcStyleDuration']-a['RecalcStyleDuration'])*1e3,(d['LayoutDuration']-a['LayoutDuration'])*1e3,d['Nodes']))
    T('टीम','#bn [data-k=tm]');T('विभाग','#bn [data-k=dl]');T('विभाग खोला','main [data-a=fdep]');T('अंदर','main [data-a=dp]');T('टिक','main [data-a=pick]');T('नाम','#send [data-a=fs]');T('होम','#bn [data-k=h]');T('मेन्यू','#hb');T('मेन्यू बंद','#dc [data-a=close]');T('सुझाव','[data-a=sgo]');T('मेन्यू','#hb');T('काम लिस्ट','#dc [data-k=tr]');T('पेड़ खोला','main [data-a=tro]');T('होम','#bn [data-k=h]');T('काम खोला','main [data-lp]');T('बंद','#dc [data-a=close]')
