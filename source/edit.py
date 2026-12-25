from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':800}).new_page();g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.add_init_script(open('mock.js').read())
    a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(220));R=lambda q='main':g.inner_text(q).replace('\n','|');n=[0]
    V=lambda:g.eval_on_selector_all('#dc textarea' if g.evaluate('dlg.open') else 'main textarea','E=>E.map(e=>e.value)')
    def sh():n[0]+=1;g.screenshot(path=f'x{n[0]}.png')
    def hold(s,ms=600,shot=0):
        q=g.locator(s).first.bounding_box();g.mouse.move(q['x']+q['width']/2,q['y']+q['height']/2);g.mouse.down();g.wait_for_timeout(ms)
        if shot:print('पकड़े हुए:',R('#dc')[:60]);sh()
        g.mouse.up();g.wait_for_timeout(300)
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400)
    a('.mic');print('सिर्फ टैप:',R('#dc')[:60],g.evaluate('LOG'));a('.big-mic');print('big टैप LOG',g.evaluate('LOG'),V());
    g.evaluate("SAY=[];LOG.length=0");a('#dc header button');g.evaluate("SAY=['झुमके पेकिन']");hold('.mic',700,1);print('छोड़ा',V(),g.evaluate('LOG'));sh()
    g.fill('textarea','राहुल को झुमकी पैक करनी है');a('[data-a=eok]');print('सुधारा',R('#dc')[-90:]);sh()
    g.evaluate("SAY=['नीखेल पायल','पायल पर रेट','पाल पर']");hold('.big-mic');print('सही अंदाज़ा',V())
    g.evaluate("PAUSE='माला की';SAY=['गिनती करनी है'];LOG.length=0");hold('.big-mic',700);print('बीच में रुका',V(),g.evaluate('LOG'))
    g.locator('textarea').first.fill('पहला बदला');a('#dc header button');a('main [data-k=bx]');print('बंद करके',V());sh()
    a('main [data-a=pgive]');print('दिया',R('#toast'),R()[40:200])
    a('.pen');g.wait_for_timeout(100);print('pencil',g.evaluate("document.activeElement.dataset.et"));g.keyboard.type(' आज ही');g.keyboard.press('Enter');g.wait_for_timeout(200);print(R()[40:160])
    a('#bn [data-a=compose]');a('main [data-a=gvp]');g.fill('#cmd','ट्रे साफ करना');sh();g.keyboard.press('Enter');g.wait_for_timeout(250);print('लिखकर done',R()[-170:]);a('.pen');g.fill('textarea','ट्रे और शीशा साफ करना');sh();a('#send button.f');print('दिया',R('#toast'),'शीशा' in R())
    a('main .tt');g.fill('#etitle','दिया हुआ काम सुधरा');g.locator('#etitle').blur();a('#dc header button');print('दिए को सुधारा','दिया हुआ काम सुधरा' in R())
    a('#bn [data-a=compose]');a('main [data-a=ai]');print('page',R('#dc')[:60]);hold('.big-mic');print('मेंबर page',V());g.fill('#dc textarea','');a('#dc [data-a=eok]');print('खाली=हटा',g.locator('textarea').count(),g.locator('#dc .ln').count())
    g.set_viewport_size({'width':360,'height':640});hold('.big-mic');print(g.evaluate('document.documentElement.scrollWidth'))
    print('ERR',er)
o=Image.new('RGB',(400*n[0],800),'gray')
for i in range(n[0]):o.paste(Image.open(f'x{i+1}.png').convert('RGB'),(400*i,0))
o.save('edit.png')
