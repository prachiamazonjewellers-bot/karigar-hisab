from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w))
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300)
    for t in('काउंटर साफ करना','बिल मिलाना'):
        a('#bn [data-k=tm]');a('main .nb:has-text("मैनेजर")');g.fill('#cmd',t);a('#send button.f');a('#send button.f')
    a('#hb');a('#hb') if not g.locator('#dc [data-a=out]').count() else 0;a('[data-a=out]');g.keyboard.type('2222');g.wait_for_timeout(300);a('main .wk [data-k=h]');print([e.inner_text().replace('\n',' ') for e in g.locator('.shd').all()]);g.screenshot(path='mm.png');print(er)
