s=open('/home/claude/st_test.py').read();i=s.index("    M=lambda")
s=s[:i]+'''    g.add_init_script("window.claude={use:async n=>n==='downloads'?{save:async f=>{window.sv=f;if(window.no)throw{code:'declined'}}}:null}")
    g.goto(U);g.wait_for_timeout(300)
    for q in ['1010','1010','2020','2020']:pin(q)
    a('[data-a=menu]');a('.side [data-k=bk]');a('[data-a=bksave]');print(R('#toast'),g.evaluate('[sv.filename,sv.data.length]'),R('main')[:120]);g.evaluate('window.no=1');a('[data-a=bksave]');print(R('#toast'));sh(8);print('ERR',er)
'''
exec(compile(s,'t5','exec'))
