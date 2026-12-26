from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']);er=[];n=[0];g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.add_init_script('window.SAY=["राहुल को कांच साफ करना है"];'+open('mock.js').read());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='main':g.inner_text(s).replace('\n','|')
    def sh():n[0]+=1;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/z{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300);a('[data-a=flip]');a('#bn .plus',500);a('#dc button:has-text("बिना फोटो")',500)
    for _ in(1,2):
        m=g.locator('.mic').bounding_box();g.mouse.move(m['x']+25,m['y']+25);g.mouse.down();g.wait_for_timeout(600);g.mouse.up();g.wait_for_timeout(900)
        if g.locator('#dc [data-sn]').count():break
    print('पहले',g.inner_text('.psg .on'));sh();a('[data-a=snpri][data-k=h]');print('बदला',g.inner_text('.psg .on'),'| नाम टिका',g.locator('#dc .ch.on').count());sh()
    a('[data-a=sngo]');a('[data-a=gsec][data-k=d]');a('main .wk:has-text("कांच") .gx');print('काम में:',R('#dc .seg >> nth=1'),'→',g.locator('#dc .seg >> nth=1').locator('.on').inner_text());a('#dc header button')
    a('[data-a=flip]');a('#bn [data-k=dl]');a('main .nb');a('main .nb');a('main .ln:has-text("चेक")');a('#send button:has-text("राहुल")');
    if not g.locator('.gs4').count():a('#send button.f')
    a('[data-a=gpri][data-k=h]');sh();a('[data-a=gsec][data-k=w]');print(R('#toast'),[e.inner_text().replace('\n','|')[:60] for e in g.locator('main .wk').all()]);print(er)
    o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/z{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('pr.png')
