import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':900},device_scale_factor=2);g.set_default_timeout(9000);g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    c=g.context.new_cdp_session(g);c.send('Emulation.setCPUThrottlingRate',{'rate':6});c.send('Performance.enable')
    M=lambda:{m['name']:m['value'] for m in c.send('Performance.getMetrics')['metrics']}
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(1500);print('खुलना ms',g.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd|0"))
    g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(1200)
    g.evaluate("""()=>{window.tk=async s=>{const e=document.querySelector(s);if(!e)return -1;const t=performance.now();e.click();const j=performance.now()-t;await new Promise(r=>requestAnimationFrame(()=>setTimeout(r)));return [Math.round(j),Math.round(performance.now()-t)]}}""")
    for n,s in [('सब','.fb [data-k=a]'),('आज','.fb [data-k=d]'),('विभाग','#bn button:nth-child(2)'),('टीम','#bn [data-k=tm]'),('होम','#bn [data-k=h]'),('मेन्यू','#hb'),('हिसाब','#dc [data-k=hs]'),('होम','#bn [data-k=h]'),('काम','main .wk .gx')]:
        a=M();r=g.evaluate("s=>tk(s)",s);g.wait_for_timeout(500);z=M();print(n,'js/पूरा',r,{k:round((z[k]-a[k])*1000) for k in ('ScriptDuration','LayoutDuration','RecalcStyleDuration','TaskDuration')},'nodes',int(z['Nodes']))
