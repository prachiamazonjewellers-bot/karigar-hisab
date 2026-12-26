from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']);er=[]
    for say in ('राहुल को ज़रूरी पायल पर रेट डालना है','राहुल को रैक साफ करना है'):
        g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script('window.SAY=["'+say+'"];'+open('mock.js').read());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400);g.click('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300)
        R=lambda s:g.inner_text(s).replace('\n','|')
        # कोने का माइक
        m=g.locator('.mic').bounding_box();g.mouse.move(m['x']+20,m['y']+20);g.mouse.down();g.wait_for_timeout(1300);g.mouse.up();g.wait_for_timeout(1500);g.screenshot(path='sn.png');q=g.locator('[data-a=pgive]');print('माइक',q.count());q.first.click();g.wait_for_timeout(300);ask=g.locator('.gs4').count()
        if ask:g.click('[data-a=gsec][data-k=r]');g.wait_for_timeout(300)
        print(' पूछा',ask,R('#toast'),'|',R('#ttl'))
        # + कैमरा, बिना फोटो
        g.click('#bn [data-k=h]');g.click('#bn .plus');g.wait_for_timeout(500);g.locator('#dc button:has-text("बिना फोटो")').first.click();g.wait_for_timeout(500)
        for _ in(1,2):
            m=g.locator('.mic').bounding_box();g.mouse.move(m['x']+25,m['y']+25);g.mouse.down();g.wait_for_timeout(600);g.mouse.up();g.wait_for_timeout(900)
            if g.locator('#dc [data-sn]').count():break
        g.wait_for_timeout(1)
        if g.locator('#dc [data-sn]').count() and not g.input_value('#dc [data-sn] >> nth=0'):g.fill('#dc [data-sn] >> nth=0','रैक जमाना है')
        g.wait_for_timeout(300);print('  ',R('#dc')[:160]);k=g.locator('#dc [data-a=snw]:has-text("राहुल"), #dc button:has-text("राहुल")');k.count() and g.locator('#dc .on:has-text("राहुल")').count()==0 and k.first.click();g.wait_for_timeout(200)
        print('  बटन:',g.inner_text('#dc .psg .on'));g.locator('[data-a=sngo]').first.click();g.wait_for_timeout(300);ask=g.locator('.gs4').count();print('कैमरा पूछा',ask)
        if ask:g.click('[data-a=gsec][data-k=w]');g.wait_for_timeout(300)
        print(' ',R('#toast'))
    print(er)
