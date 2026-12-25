from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0];g=b.new_page(viewport={'width':360,'height':780});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));R=lambda s='#dc':g.inner_text(s).replace('\n','|')[:330]
    def sh():n[0]+=1;g.wait_for_timeout(80);g.screenshot(path=f'/tmp/j{n[0]}.png')
    a('[data-a=demo]')
    # फोटो वाला काम
    g.keyboard.type('1111');g.wait_for_timeout(300);a('#bn .plus',500);g.set_input_files('[data-snap]','/tmp/b.jpg') if g.locator('[data-snap]').count() else a('[data-a=nosnap]');g.wait_for_timeout(700)
    g.locator('.snc textarea').first.fill('पायल पर रेट डालना है');g.wait_for_timeout(100);g.locator('.snc textarea').first.blur();g.wait_for_timeout(150);g.locator('.snc .ch').nth(1).click();g.wait_for_timeout(150);a('[data-a=sngo]',700)
    a('#hb');a('[data-a=out]');g.keyboard.type('3333');g.wait_for_timeout(300);T='main .ln:has-text("पायल पर रेट") .tt';a(T);print('टीम',R());sh()
    a('.s3h');print(' थोड़ा',R('#toast'),g.locator('.s3 .on').inner_text(),'खुला',g.locator('.s3').count());g.set_input_files('#dc [data-photo=a]','/tmp/b.jpg');g.wait_for_timeout(700);print(R('.pcs'));sh();a('.s3f');print(' हो गया',R('#toast'),'बंद',g.locator('.s3').count()==0)
    a('main .ln:has-text("पार्सल") .tt');a('.s3f');print('फोटो ज़रूरी वाला',R('#toast'),'|',R()[:200]);g.set_input_files('#dc [data-photo=z]','/tmp/b.jpg');g.wait_for_timeout(700);print(R('#toast'))
    a('.cam',100) if 0 else None;g.set_input_files('.cam input','/tmp/b.jpg');g.wait_for_timeout(600);print('अपना काम',R());sh();a('#dc header button');a('[data-a=flip]');a('main .tt');sh();a('#dc header button');a('[data-a=flip]')
    a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);x=g.locator('main [data-lp]').first.bounding_box();g.mouse.move(x['x']+90,x['y']+15);g.mouse.down();g.wait_for_timeout(700);g.mouse.up();g.wait_for_timeout(250);print('ओनर दबाकर',R());a('#dc header button');a('main [data-lp]');print('ओनर',R()[:250]);sh();a('#dc header button');a('#hb');a('#dc [data-k=hs]');a('main [data-k=b]');print(R('main')[:260]);print(g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(370*n[0],780),'gray');[o.paste(Image.open(f'/tmp/j{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('job.png')
