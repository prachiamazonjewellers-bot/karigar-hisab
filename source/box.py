from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800});g=c.new_page();g.set_default_timeout(4000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    g.add_init_script("""window.claude={use:n=>Promise.resolve(n==='sample'?{json:()=>new Promise(r=>setTimeout(()=>r([{title:'पायल पर रेट डालना है',staff:['सोनू'],per:'w',pri:'n'}]),700))}:null)};window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>this.onstart(),10);setTimeout(()=>{this.onresult({resultIndex:0,results:[Object.assign([{transcript:'पायल रेट'}],{isFinal:true})]});this.onend()},400)}stop(){}}""")
    a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(200));k=lambda q:(g.keyboard.type(q),g.wait_for_timeout(400));U='file:///home/claude/prachi-staff-task.html';R=lambda q:g.inner_text(q).replace('\n','|')
    g.goto(U);g.wait_for_timeout(300)
    for q in ['1010','1010','2020','2020']:k(q)
    a('main [data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .p')
    a('.mic');g.wait_for_timeout(350);print('instant',R('#dc')[-110:]);g.wait_for_timeout(900);print('after AI',R('#dc')[-110:])
    a('.big-mic');a('#dc header button');g.wait_for_timeout(1500);print('closed while speaking',R('main'),R('#toast'))
    g.reload();g.wait_for_timeout(300);k('1010');print('reload',R('main'))
    for q in ['2020','3030']:a('#hb');a('.tri [data-a=out]');k(q);print(q,R('main'))
    print('ERR',er)
