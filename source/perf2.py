import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,F in [('पहले','/tmp/before.html'),('अब','/home/claude/prachi-staff-task.html')]:
        c=b.new_context(viewport={'width':360,'height':740});g=c.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.abort());s=c.new_cdp_session(g);g.goto('file://'+F);g.wait_for_timeout(500);g.click('[data-a=demo]');g.keyboard.type('3333');g.wait_for_timeout(300)
        import base64,io,random
        from PIL import Image
        im=Image.frombytes('RGB',(900,1200),random.Random(1).randbytes(900*1200*3)).resize((900,1200));f=io.BytesIO();im.save(f,'JPEG',quality=40);open('/tmp/n.jpg','wb').write(f.getvalue())
        for i in range(6):
            g.set_input_files('.cam input','/tmp/n.jpg');g.wait_for_timeout(350);g.set_input_files('#dc [data-own=z]','/tmp/n.jpg');g.wait_for_timeout(350);g.fill('#owt',f'काम {i}');g.click('[data-a=ownsv][data-k=f]');g.wait_for_timeout(150)
        g.evaluate("document.querySelector('#hb').click()");g.click('[data-a=out]');g.keyboard.type('1111');g.wait_for_timeout(300);g.click('#hb');g.click('#dc [data-k=ck]');g.wait_for_timeout(800);s.send('Emulation.setCPUThrottlingRate',{'rate':6})
        r=g.evaluate("()=>{const t=performance.now();for(let i=0;i<10;i++){dispatchEvent(new Event('data'))}return performance.now()-t}");r2=g.evaluate("()=>{const t=performance.now();document.querySelector('[data-a=redo]').click();document.body.offsetHeight;return performance.now()-t}");print(name,'10 खबरें %.0f ms'%r,'| जाँच पेज पर एक टच %.0f ms'%r2,'| page',len(g.content())//1024,'KB');c.close()
