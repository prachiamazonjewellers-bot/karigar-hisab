from playwright.sync_api import sync_playwright
J="""()=>{const o={};const add=(k,e)=>{(o[k]??={n:0,s:new Set}).n++;o[k].s.add(e.tagName+'.'+(e.className?.baseVal??e.className)+'#'+e.id)};
for(const e of document.querySelectorAll('*')){for(const ps of ['','::before','::after']){const c=getComputedStyle(e,ps||null);if(ps&&c.content==='none')continue;const r=e.getBoundingClientRect();if(!ps&&!r.width)continue;
if((c.backdropFilter||'none')!=='none')add('BLUR '+c.backdropFilter,e);if(c.filter!=='none')add('FILTER '+c.filter,e);if(c.animationName!=='none')add('ANIM '+c.animationName,e);if(c.transitionDuration!=='0s')add('TRANS '+c.transitionProperty.slice(0,40)+c.transitionDuration,e);if(c.position==='fixed')add('FIXED',e);if(c.backgroundAttachment.includes('fixed'))add('BGFIX',e);if(c.backgroundImage.includes('gradient')&&r.width*r.height>30000)add('BIGGRAD x'+(c.backgroundImage.match(/gradient\\(/g)||[]).length,e);if(c.boxShadow!=='none')add('SHADOW x'+(c.boxShadow.match(/rgb/g)||[]).length+' blur'+Math.max(...[...c.boxShadow.matchAll(/(-?[\\d.]+)px/g)].map(x=>+x[1])),e);if(c.maskImage!=='none')add('MASK',e)}}
return Object.entries(o).map(([k,v])=>k+' ×'+v.n+' '+[...v.s].slice(0,5).join(' | ').slice(0,190))}"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':900});g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(500)
    for n,s in [('होम',None),('मेन्यू','#hb')]:
        if s:g.click(s);g.wait_for_timeout(400)
        print('==',n);[print(x) for x in g.evaluate(J)]
    # cloud startup
    q=b.new_page(viewport={'width':424,'height':900});c=q.context.new_cdp_session(q);c.send('Emulation.setCPUThrottlingRate',{'rate':6});q.goto('file:///home/claude/cloud/public/app.html');q.wait_for_timeout(1500);print('असली app खुलना',q.evaluate("[performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd|0,...performance.getEntriesByType('paint').map(x=>x.name+' '+(x.startTime|0))]"))
