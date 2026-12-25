from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':900});g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);g.click('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300)
    print(g.evaluate("""(()=>{const o=[];let e=document.querySelector('.bkm');for(;e&&e!==document.body;e=e.parentElement){const c=getComputedStyle(e);o.push([e.tagName,e.className,Math.round(e.getBoundingClientRect().top),c.paddingTop,c.marginTop])}const h=document.querySelector('header').getBoundingClientRect();o.push(['header',h.top,h.bottom,getComputedStyle(document.querySelector('header')).marginBottom]);o.push([...document.querySelector('.bkm').parentElement.parentElement.children].map(x=>x.tagName+'.'+x.className+':'+Math.round(x.getBoundingClientRect().top)+'-'+Math.round(x.getBoundingClientRect().bottom)));return JSON.stringify(o)})()"""))
    g.screenshot(path='gp.png')
