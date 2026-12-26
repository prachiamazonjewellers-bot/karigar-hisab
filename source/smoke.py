from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[];c=0
    for pin in('1111','2222','3333'):
        g=b.new_page(viewport={'width':424,'height':900});g.set_default_timeout(3000);g.on('pageerror',lambda e:er.append((pin,str(e))));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300);g.click('[data-a=demo]');g.keyboard.type(pin);g.wait_for_timeout(250)
        assert g.locator('#bn').count(),pin
        T=lambda:g.evaluate("[...new Set([...document.querySelectorAll('main [data-a=tab],#dc [data-a=tab],#bn [data-k]')].map(e=>e.dataset.k))]")
        g.click('#hb');g.wait_for_timeout(100);seen=set();todo=set(T())|({'pn','nf','rp','bk','pl','ai','n','b','w','sg','nt'} if pin=='1111' else {'nt','hs','dl','rj'})
        for k in todo:
            g.evaluate("k=>{document.querySelector('#dc [data-a=close]')?.click();const x=document.createElement('button');x.dataset.a='tab';x.dataset.k=k;document.querySelector('main').append(x);x.click()}",k);g.wait_for_timeout(120);c+=1
            for s in('.wk .phx','.wk .wt','main .bxe'):
                q=g.locator(s)
                if q.count():q.first.click();g.wait_for_timeout(80);c+=1;(g.locator('#dc header button').first.click() if g.locator('#dc header button').count() else 0);g.wait_for_timeout(60)
    print(c,'जगह देखी',er)
