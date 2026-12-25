from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import io
D=[('आपका',424,943,2.547),('Samsung',384,854,2.8125),('छोटा',320,711,2.25),('बड़ा',480,1067,2.25),('360',360,800,3)]
with sync_playwright() as p:
    b=p.chromium.launch();er=[];S={}
    for n,w,h,d in D:
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,is_mobile=True,has_touch=True,screen={'width':w,'height':h});g=c.new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
        a=lambda s:(g.locator(s).first.tap(),g.wait_for_timeout(200));sh=lambda k:S.setdefault(k,[]).append((n,Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((424,943))))
        a('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300);sh('team');print(n,'चौड़ाई',g.evaluate('innerWidth'),{k:[round(v) for v in g.locator(q).first.bounding_box().values()] for k,q in [('camera','.plus i'),('mic','.mic')]},g.evaluate('document.documentElement.scrollWidth'))
        g.set_input_files('.cam input','/tmp/b.jpg');g.wait_for_timeout(500);sh('own');a('#dc header button');a('#bn [data-k=at]');a('#bn [data-k=hs]');sh('hs');a('#hb');a('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);sh('owner');c.close()
    for k,L in S.items():
        for n,im in L[1:]:
            x=ImageChops.difference(L[0][1],im).convert('L').point(lambda v:255 if v>90 else 0);print(k,n,'फर्क %.2f%%'%(100*sum(1 for v in x.tobytes() if v)/399832),end=' | ')
        print()
    print(er);o=Image.new('RGB',(434*5,943),'gray');[o.paste(im,(434*i,0)) for i,im in enumerate([S['team'][0][1],S['team'][1][1],S['team'][2][1],S['own'][1][1],S['owner'][1][1]])];o.save('same.png')
