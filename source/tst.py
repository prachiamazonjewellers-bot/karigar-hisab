from playwright.sync_api import sync_playwright
from PIL import Image
import time
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':760});g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(150))
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(300)
    def give():a('#bn [data-k=h]');a('#bn [data-a=compose]');a('main [data-a=gvp]');g.fill('#cmd','ट्रे साफ');a('#send button.f');a('#send button.f')
    give();t=time.time();g.screenshot(path='q1.png');print('ऊँचाई',g.locator('#toast').bounding_box());g.wait_for_selector('#toast',state='hidden');print('कितनी देर',round(time.time()-t,1));n=g.locator('main .ln').count();give();a('#toast [data-a=undo]');print('वापस लो',n,g.locator('main .ln').count())
    a('#bn [data-a=compose]');a('#send button.f');g.screenshot(path='q2.png');print(er)
o=Image.new('RGB',(790,760),'gray')
for i in range(2):o.paste(Image.open(f'q{i+1}.png').convert('RGB'),(400*i,0))
o.save('q.png')
