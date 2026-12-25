from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':424,'height':420},device_scale_factor=2);g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400);g.click('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);g.click('main .wk [data-k=h]');g.wait_for_timeout(300);g.screenshot(path='z.png')
