from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    for q in('1111','2222'):
        g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);g.click('[data-a=demo]');g.keyboard.type(q);g.wait_for_timeout(300)
        for y in(0,99999):g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(120);n[0]+=1;g.screenshot(path=f'/tmp/o{n[0]}.png')
        if q=='1111':g.click('[data-a=sgo]');g.wait_for_timeout(200);g.evaluate('scrollTo(0,99999)');n[0]+=1;g.screenshot(path=f'/tmp/o{n[0]}.png')
    print(er);o=Image.new('RGB',(434*n[0],900),'gray');[o.paste(Image.open(f'/tmp/o{i+1}.png').convert('RGB'),(434*i,0)) for i in range(n[0])];o.save('oh.png')
