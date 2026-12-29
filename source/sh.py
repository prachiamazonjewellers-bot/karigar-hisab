from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':900});g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500);g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);g.click('#hb');g.wait_for_timeout(300)
    for s in ['body','header','#bn','.lst','.wk','.wk .phx','.dw button','.dw .ini','.dw .ln','.fb button.on','#dlg']:print(s,g.evaluate("s=>{const e=document.querySelector(s);if(!e)return 0;const c=getComputedStyle(e);return [c.boxShadow,c.backgroundImage.slice(0,420),c.backgroundColor,c.outline]}",s))
    print(g.evaluate("""()=>{for(const p of ['::before','::after']){const c=getComputedStyle(document.body,p);if(c.content!=='none')return p+c.position+c.backgroundImage.slice(0,300)}}"""))
