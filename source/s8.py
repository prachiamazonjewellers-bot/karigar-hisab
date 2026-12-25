from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':412,'height':860});g.set_default_timeout(3000);g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/styles8/index.html');g.wait_for_timeout(300);im=[]
    def sh():
        f=f'/tmp/s{len(im)}.png';g.screenshot(path=f);im.append(f);w=g.evaluate('document.documentElement.scrollWidth')
        if w>412:print('चौड़ा',len(im),w)
    for i in range(7):
        g.click(f'[data-n="{i}"]')
        if i==1:g.locator('#m [data-in]').first.click()
        if i==4:g.locator('#m [data-tr]').nth(1).click()
        if i==5:g.fill('#q','पैकिंग')
        sh()
    g.click('[data-n="0"]');g.locator('#m [data-in]').first.click();g.locator('#m [data-in]').first.click();g.click('#m [data-add]');g.fill('#oi','तौलना');g.click('#of .go8');print(g.inner_text('#ts'),'|',g.inner_text('#m').replace('\n',' ')[:120]);sh()
    g.click('[data-g="1"]');g.click('#mn')
    for i in range(8):
        g.click(f'[data-n="{i}"]')
        if i==0:g.click('[data-mic]')
        if i==1:g.fill('#nn','चेन');g.click('[data-st="1"]');g.locator('[data-w]').first.click()
        if i==2:g.click('[data-ex]')
        if i==3:g.fill('#nn','चेन');g.locator('[data-w]').nth(4).click()
        if i==4:g.locator('[data-cp]').first.click();g.fill('#nn','चेन')
        if i==5:g.click('[data-ph]')
        if i==6:g.type('[data-r="0"]','चेन');g.type('[data-r="1"]','पैकिंग')
        if i==7:g.click('#m [data-o]');g.fill('#nn','चेन')
        sh()
        if i!=1:g.click('[data-save]');print(i+1,g.inner_text('#ts'))
    print(er,len(im));W=8;o=Image.new('RGB',(W*330,2*690),'gray');[o.paste(Image.open(f).convert('RGB').resize((324,676)),(330*(k%W),690*(k//W))) for k,f in enumerate(im)];o.save('s8.png')
