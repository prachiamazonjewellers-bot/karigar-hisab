from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=[0]
    g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(4000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(400)
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w))
    def bk():g.evaluate("history.back()");g.wait_for_timeout(300)
    W=lambda:g.evaluate("(()=>{const x=document.querySelector('#exit')?'[बंद पूछा] ':'';const d=document.querySelector('#dc .sheet');return x+(document.querySelector('.sbox:not(#exit .sbox)')?'[पक्का?] ':'')+(d?'शीट:'+(d.querySelector('header .ttl,h1')?.innerText||'मेन्यू'):'पेज:'+(document.querySelector('#ttl')?.innerText||'PIN'))+' i='+(history.state?.i||0)})()")
    def show(t):print(f'{t:34}',W())
    a('[data-a=demo]');show('PIN');g.keyboard.type('1111');g.wait_for_timeout(300);show('ओनर अंदर')
    a('#bn [data-k=dl]');show('विभाग');a('main .nb');show('सिल्वर');a('main .nb');show('पायल');bk();show('back');bk();show('back');bk();show('back');bk();show('back')
    g.screenshot(path='bk.png');a('#exit [data-x=n]');show('नहीं दबाया');a('#hb');show('मेन्यू');bk();show('back');a('#hb');a('#dc [data-k=pn]');show('सेटिंग');a('main .mtl[data-k=nf]');show('नोटिफिकेशन');a('main [data-a=msg]');show('संदेश');bk();show('back');bk();show('back');bk();show('back')
    a('main .wk .gx');show('काम');a('#dc header button');show('‹ से बंद');a('#bn [data-k=tm]');a('main .nb >> nth=1');a('main [data-a=openp]');show('मेंबर');bk();show('back');bk();show('back');bk();show('back');bk();show('back')
    a('#exit [data-x=y]',500);print(g.inner_text('#exit p') if g.locator('#exit').count() else 'window बंद');a('#exit [data-x=n]')
    a('#hb');a('[data-a=out]');show('लॉगआउट');g.keyboard.type('3333');g.wait_for_timeout(300);show('स्टाफ');a('main .wk [data-k=f]');show('पक्का पूछा/फोटो');bk();show('back');a('#bn [data-k=rj]');a('#bn [data-k=dl]');a('main .bxm');show('स्टाफ सिल्वर');bk();show('back');bk();show('back');bk();show('back');print(er)
