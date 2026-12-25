from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for pin in('3333','1111'):
        er=[];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script('window.SAY=["डिब्बे खत्म हो गए हैं","कल तक चाहिए"];'+open('mock.js').read());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400);g.click('[data-a=demo]');g.keyboard.type(pin);g.wait_for_timeout(300)
        e=g.locator('main .wk').first.bounding_box();g.mouse.move(e['x']+200,e['y']+25);g.mouse.down();g.wait_for_timeout(650);g.mouse.up();g.wait_for_timeout(300)
        for _ in(1,2):
            m=g.locator('.mic').bounding_box();g.mouse.move(m['x']+20,m['y']+20);g.mouse.down();g.wait_for_timeout(1300);g.mouse.up();g.wait_for_timeout(1000)
        print(pin,'बोला →',g.input_value('#ntx') if g.locator('#ntx').count() else g.inner_text('#dc')[:80],er)
