from playwright.sync_api import sync_playwright
from PIL import Image
import json
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':360,'height':760});g=c.new_page();g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));REQ=[]
    c.route('**/fonts.googleapis.com/**',lambda r:r.abort());H={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    def api(r):
        if r.request.method=='OPTIONS':return r.fulfill(status=200,headers=H)
        if r.request.headers.get('x-goog-api-key')!='GOODKEY'+'x'*30:return r.fulfill(status=400,json={},headers=H)
        if '/models?' in r.request.url:return r.fulfill(json={'models':[{'name':'models/'+n,'supportedGenerationMethods':['generateContent']} for n in ['gemini-2.5-flash','gemini-9-flash','gemini-9-flash-lite','gemini-9-flash-image','gemini-9-pro']]},headers=H)
        REQ.append((r.request.url.split('models/')[1],r.request.post_data))
        if 'gemini-9-flash:' in r.request.url and len(REQ)>1:return r.fulfill(status=429,json={},headers=H)
        t='["ok"]' if '["ok"]' in json.loads(r.request.post_data)['contents'][0]['parts'][0]['text'][-40:] else json.dumps([{'title':'शादी के सीज़न के लिए मंगलसूत्र आगे सजाने हैं','staff':['M2'],'dept':'','per':'d','date':'','pri':'h','rep':False,'why':'शादी का सीज़न है'},{'title':'नए माल की लिस्ट बनानी है','staff':['MANAGER'],'why':'साल खत्म हो रहा है'}])
        r.fulfill(json={'candidates':[{'content':{'parts':[{'text':t}]}}]},headers=H)
    c.route('https://generativelanguage.googleapis.com/**',api)
    g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(500);R=lambda s='main':g.inner_text(s).replace('\n','|')
    a=lambda s,w=250:(g.locator(s).first.click(),g.wait_for_timeout(w));n=[0]
    def sh():n[0]+=1;g.screenshot(path=f'/tmp/s{n[0]}.png')
    a('[data-a=demo]');g.keyboard.type('1111');g.wait_for_timeout(400);print('होम',R());sh()
    a('[data-a=sgive]');print(R('#toast'));print(R()[60:420]);a('#toast [data-a=undo]')
    a('#bn [data-k=mn]');a('main [data-k=pn]');a('main [data-k=ai]');print('AI page',R());sh()
    g.fill('#gk','BADKEY'+'x'*30);a('main form .p',500);print('गलत चाबी',R('#toast'));g.fill('#gk','GOODKEY'+'x'*30);a('main form .p',900);print('सही',R('#toast'),R()[:120])
    a('#bn [data-k=h]');print('होम AI',R()[50:520]);sh();print([u for u,_ in REQ]);q=json.loads(REQ[-1][1])['contents'][0]['parts'][0]['text'];print('नाम गए?',[x for x in ['राहुल','पूजा','अमित','1111'] if x in q],len(q))
    a('main .sug .tt');print('सुझाव page',R()[:300]);sh();a('[data-a=pno]');print(R('#toast'))
    a('#bn [data-k=mn]');a('main [data-k=pn]');a('main [data-k=ai]');a('[data-a=aioff]');print(R('#toast'));print('backup में चाबी?', 'overscroll',g.evaluate('getComputedStyle(document.body).overscrollBehaviorY'),g.evaluate('document.documentElement.scrollWidth'),er)
    o=Image.new('RGB',(370*n[0],760),'gray');[o.paste(Image.open(f'/tmp/s{i+1}.png').convert('RGB'),(370*i,0)) for i in range(n[0])];o.save('sug.png')
