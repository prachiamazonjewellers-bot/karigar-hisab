from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500);g.click('[data-a=demo]');g.wait_for_timeout(300);print(g.inner_text('main')[:120]);g.keyboard.type('2222');g.wait_for_timeout(500);print(g.inner_text('body')[:200]);g.screenshot(path='mg.png')
