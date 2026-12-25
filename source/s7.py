from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/styles7/index.html');o=Image.new('RGB',(400*4,770*2),'gray')
    for i in range(7):
        g.click(f'#ns [data-n="{i}"]')
        if i==4:g.click('#mn')
        g.wait_for_timeout(80);a=g.inner_text('#m');print(i+1,g.evaluate('document.documentElement.scrollWidth'));g.screenshot(path='/tmp/s.png');o.paste(Image.open('/tmp/s.png').convert('RGB'),(400*(i%4),770*(i//4)))
    g.click('#ok');g.wait_for_timeout(100);print(g.inner_text('#ok'),er);o.save('s7.png')
