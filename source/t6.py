from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':800},accept_downloads=True);g=c.new_page();er=[];net=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.on('request',lambda r:net.append(r.url) if r.url.startswith('http') else 0)
    g.add_init_script("window.webkitSpeechRecognition=class{start(){setTimeout(()=>{this.onstart();this.onresult({resultIndex:0,results:[Object.assign([{transcript:'सोनू को पायल पैकिंग'}],{isFinal:true})]});this.onend()},50)}stop(){}};window.SpeechRecognition=window.webkitSpeechRecognition")
    U='file:///home/claude/prachi-staff-task.html';a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(350));pin=lambda x:(g.keyboard.type(x),g.wait_for_timeout(450))
    g.goto(U);g.wait_for_timeout(300)
    for q in ['1010','1010','2020','2020']:pin(q)
    a('[data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .go');a('.mic');g.wait_for_timeout(300);print(g.inner_text('#dc').replace('\n','|'));a('[data-a=pgive]')
    g.goto(U);g.wait_for_timeout(300);pin('3030');print('saved',g.inner_text('main').replace('\n','|'));a('[data-a=menu]');a('[data-a=out]');pin('1010');a('[data-a=menu]');a('.side [data-k=bk]')
    with g.expect_download() as d:g.locator('[data-a=bksave]').click()
    print(d.value.suggested_filename,'net',net,'ERR',er)
