from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for dic in ['null','slow','bad','ok']:
        g=b.new_context(viewport={'width':390,'height':800}).new_page();g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.add_init_script("""const M='%s',cb={};window.used=[];window.claude={use:n=>n!=='dictation'||M==='null'?Promise.resolve(null):M==='slow'?new Promise(()=>{}):Promise.resolve({onPartial(){},onFinal:f=>cb.f=f,onState:f=>cb.s=f,stop:async()=>{},start:async()=>{used.push('claude');if(M==='bad')throw{code:'not_granted'};cb.s({state:'listening'});cb.f({text:'सोनू को पायल पैकिंग'});cb.s({state:'idle'})}})};
        window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){used.push('chrome');setTimeout(()=>{this.onstart();this.onresult({resultIndex:0,results:[Object.assign([{transcript:'सोनू को पायल पैकिंग'}],{isFinal:true})]});this.onend()},50)}stop(){}}"""%dic)
        a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(430));pin=lambda x:(g.keyboard.type(x),g.wait_for_timeout(500))
        g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300)
        for q in ['1010','1010','2020','2020']:pin(q)
        a('main [data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .p');a('.mic');g.wait_for_timeout(200)
        if dic=='bad':print(g.inner_text('#toast'));a('.big-mic');g.wait_for_timeout(200)
        print(dic,g.evaluate('used'),g.inner_text('#dc').replace('\n','|'))
    print('ERR',er)
