from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for err,late,cl in [('not-allowed',0,1),('no-speech',1,1),('network',0,0),('',0,1)]:
        g=b.new_context(viewport={'width':390,'height':800}).new_page();g.on('pageerror',lambda e:er.append(str(e)))
        g.add_init_script(("window.claude={use:async()=>null};" if cl else "")+"window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>{const E='%s';if(!E||%d)this.onstart();if(E){this.onerror({error:E})}else this.onresult({resultIndex:0,results:[Object.assign([{transcript:'सोनू को पायल पैकिंग'}],{isFinal:true})]});this.onend()},60)}stop(){}}"%(err,late))
        a=lambda s:(g.locator(s).first.click(),g.wait_for_timeout(350));pin=lambda x:(g.keyboard.type(x),g.wait_for_timeout(450))
        g.goto('file:///home/claude/prachi-staff-task.html');g.wait_for_timeout(300)
        for q in ['1010','1010','2020','2020']:pin(q)
        a('[data-a=person]');g.fill('#pname','सोनू');g.fill('#ppin','3030');a('#dlg .go');a('.mic');g.wait_for_timeout(300)
        print(err or 'ok','|',g.inner_text('#toast').replace('\n',''),'|',g.inner_text('#dc').replace('\n','|'))
    print('ERR',er)
