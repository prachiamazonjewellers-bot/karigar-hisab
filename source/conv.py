import re
p='st/js/ui.js';s=open(p).read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,n):
    global s;assert s.count(a)==1,(s.count(a),a);i=s.index(a);s=s[:i]+n+s[s.index(b,i+1):]
# exclusive primary/secondary buttons
r("class=\"b ${i?'':'go'}\"","class=\"${i?'s':'p'} fit\"")
r("class=\"b f ${F.sids.length?'go':''}\"","class=\"f ${F.sids.length?'p':'s'}\"")
r("class=\"b f ${D.length?'go':''}\"","class=\"f ${D.length?'p':'s'}\"")
r("class=\"b ${g?'':'go'}\"","class=\"fit ${g?'s':'p'}\"")
s=s.replace('class="b go f"','class="p f"').replace('class="b go xl f"','class="p xl f"').replace('class="b go"','class="p fit"').replace('class="b f"','class="@s f"').replace('class="b w"','class="@s w"').replace('class="b"','class="@s"')
assert not re.search(r'class="b[ "]',s),re.findall(r'class="b[ "].{40}',s)
MAP={'gl':'card','rows':'lst','row':'ln','x':'gx','m':'mu','s':'','big':'lg','sg':'seg','tk':'tkb','tb':'tbx','av':'ini','gal':'glr','st':'stk','hb':'bar1','chip':'ch','wrap':'','@s':'s'}
def tok(t):return ' '.join(x for x in (MAP.get(w,w) for w in t.split(' ')) if x)
def cls(m):
    v=m.group(1);out=''
    for part in re.split(r'(\$\{[^}]*\})',v):
        if part.startswith('${'):out+=re.sub(r"'([\w -]*)'",lambda q:"'"+(q.group(1) if q.group(1) in('s','p') else tok(q.group(1)))+"'",part)
        else:
            l=re.match(r'\s*',part).group();t=re.search(r'\s*$',part).group() if part.strip() else '';out+=l+tok(part.strip())+t
    return 'class="'+out+'"'
s=re.sub(r'class="([^"]*)"',cls,s)
s=s.replace('<h3>','<h4>').replace('</h3>','</h4>').replace('<h2>','<h3>').replace('</h2>','</h3>')
# pressed state -> theme's .on
r('<button class="ch" aria-pressed="${!!on}"','<button class="ch ${on?\'on\':\'\'}" aria-pressed="${!!on}"')
cut("const seg=a=>","\n","const seg=a=>`<div class=\"seg\" role=\"group\">${a.map(([on,act,t,x])=>`<button class=\"${on?'on':''}\" aria-pressed=\"${!!on}\" data-a=\"${act}\" ${x||''}>${t}</button>`).join('')}</div>`;")
r("<div class=\"tabs\">","<div class=\"chips tabs\">");r("map(x=>`<button aria-pressed=\"${x.id===(s?.id||'')}\"","map(x=>`<button class=\"ch ${x.id===(s?.id||'')?'on':''}\" aria-pressed=\"${x.id===(s?.id||'')}\"")
# login
r('<div class="hero full"><div class="corner">${sun()}</div><div class="c stk" style="gap:20px">${h}</div></div>','<main class="full"><div class="corner">${sun()}</div><div class="card c stk">${h}</div></main>')
r('<p class="card">नमूने के PIN','<p class="mu">नमूने के PIN')
# header
r('<button class="md" data-a="flip"','<button class="hbt" data-a="flip"')
cut("const top=h=>","\n","const top=h=>h.replace('</header>',()=>'</header>'+demoNote()+hop());")
r('<button class="md bell"','<button class="hbt bell"');r("`<i>${n>9?'9+':n}</i>`","`<em class=\"bdg\">${n>9?'9+':n}</em>`")
cut("const bar=(t,sub","\n","const bar=(t,sub='',bk='')=>`<header><button id=\"hb\" ${bk||'data-a=\"menu\"'} aria-label=\"${bk?'वापस':'मेन्यू'}\">${bk?'‹':'☰'}</button><span id=\"ttl\">${t}${sub?`<small>${sub}</small>`:''}</span>${bell()}${sun()}</header>`;")
r('class="p fit" data-a="panel" data-k="${S.base}"','class="ch on" data-a="panel" data-k="${S.base}"');r('`<button class="s" data-a="enter"','`<button class="ch ${s.id===S.me?\'cur\':\'\'}" data-a="enter"')
# icons from the theme file + matching ones
i=s.index("const IC={");j=s.index("};",i)
extra=""",home:'<path d="M4 10.5 12 4l8 6.5V19a1 1 0 0 1-1 1h-4v-5H9v5H5a1 1 0 0 1-1-1z"/>',issue:'<path d="M7 17 17 7M8 7h9v9"/>',ledger:'<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11M9 8h6"/>',day:'<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16"/>',design:'<circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/>',kar:'<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-4 3.5-6 7-6s7 2 7 6"/>',lists:'<circle cx="7" cy="8" r="2.5"/><circle cx="16" cy="7" r="2.5"/><circle cx="12" cy="16" r="3"/>',set:'<path d="M5 8h9M18 8h1M5 16h1M10 16h9"/><circle cx="16" cy="8" r="2"/><circle cx="8" cy="16" r="2"/>',pin:'<circle cx="8" cy="15" r="4"/><path d="M11 12.5 19 5M16 8l2.5 2.5"/>',stock:'<path d="M3.5 8 12 4l8.5 4v8L12 20l-8.5-4z"/><path d="M3.5 8 12 12l8.5-4M12 12v8"/>',appr:'<circle cx="12" cy="12" r="8"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',warn:'<path d="M12 4.500 20.500 19h-17zM12 10v4M12 16.500h.01"/>'"""
s=s[:j]+extra+s[j:]
s=s.replace("give:'<path d=\"M12 5v14M5 12h14\"/>'","give:'<circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M12 8v8M8 12h8\"/>'").replace('rx="4"/><path d="M8 3v4M16 3v4','rx="3"/><path d="M8 3v4M16 3v4')
r("`<button class=\"${c}\" ${a} ${on?'aria-current=\"page\"':''}>${ico(k)}<span>${l}</span></button>`","`<button class=\"${on?'on':c}\" ${a} ${on?'aria-current=\"page\"':''}><i>${ico(k)}</i><span>${l}</span></button>`")
r('<nav class="strip"><div>','<nav id="bn">');r("+P('m')}</div></nav>","+P('m')}</nav>")
r('<button class="mic" data-a="ai">','<button class="mic s" data-a="ai">')
# side menu as glossy tiles
i=s.index(" if(x.k==='menu'){");j=s.index("\n const photo=",i)
s=s[:i]+""" if(x.k==='menu'){const R=role(),i=(k,ic,l,n='')=>`<button class="mt ${S.tab===k?'cur':''}" data-a="tab" data-k="${k}" ${S.tab===k?'aria-current="page"':''}><i>${ico(ic)}</i><b>${l}</b>${n?`<em class="bdg">${n}</em>`:''}</button>`;let m='';try{m=localStorage.getItem('prachi-mode')||''}catch{}
  h=`<div class="r"><div class="gx"><h1>प्राची</h1><p class="mu">${R==='team'?esc(man(S.me)?.name):PAN[R][0]+' पैनल'}</p></div><button class="hbt" data-a="close" aria-label="बंद करो">${svg('<path d="M6 6l12 12M18 6L6 18"/>')}</button></div>
  ${panels().length?`<div class="seg pan">${panels().map(k=>`<button class="${k===R?'on':''}" data-a="panel" data-k="${k}" ${k===R?'aria-current="page"':''}>${svg(PAN[k][1])}<span>${PAN[k][0]}</span></button>`).join('')}</div>`:''}
  <div class="mgrid">${R==='team'?i('h','day','मेरे काम')+(can('att')?i('at','at','हाज़िरी लगाओ'):'')+(can('hist')?i('hs','ledger','मेरा हिसाब'):''):(can('chk')?i('ck','appr','जाँच करो',L.waiting().length||''):'')+i('sg','lists','आज के सुझाव',ideas().length||'')+i('n','warn','ध्यान दो',warn().length||'')+(R==='owner'?i('b','day','बोर्ड')+i('hs','ledger','हिसाब'):'')+(can('matt')?i('at','at','हाज़िरी'):'')+(can('rep')?i('w','issue','रिपोर्ट'):'')+(R==='owner'?i('pn','pin','पैनल और PIN')+i('s','kar','टीम और PIN')+i('d','set','विभाग और काम')+i('bk','stock','Backup'):'')}</div>
  <h4>रंग</h4>${seg([['','फ़ोन'],['light','लाइट'],['dark','डार्क']].map(([k,t])=>[m===k,'mode',t,`data-k="${k}"`]))}<button class="s f" style="margin-top:16px" data-a="out">लॉगआउट</button><p class="mu c" style="margin-top:10px">हिसाब अभी इसी फ़ोन में है।</p>`}"""+s[j:]
# history summary = theme ticket
i=s.index('`<div class="card nums">');j=s.index("${t.H.slice(0,150)",i)
s=s[:i]+"`<div class=\"tk\"><div class=\"th\"><div><b>काम पूरे</b><div class=\"mu\">${t.all} में से ${t.f}</div></div><div class=\"tn\">${t.pc}<small>%</small></div></div><div class=\"sm\">${[[t.left,'बाकी'],[t.redo,'दोबारा'],[t.came,'दिन आए']].map(([n,l])=>`<div><span>${l}</span><b>${n}</b></div>`).join('')}</div></div>"+s[j:]
r("class=\"${S.tab==='b'?'wide':''}\"","class=\"${S.tab==='b'?'wd':''}\"")
s=s.replace('class=""','').replace(' class=" "','')
open(p,'w').write(s)
print(sorted(set(re.findall(r'class="([^"$]*)"',s))))
p='st/js/app.js';s=open(p).read()
r("paint($('app'),screen())","paint($('root'),screen())");s=s.replace('<span class="x">','<span class="gx">')
r("'<button data-a=\"undo\">वापस लो</button>'","'<button class=\"p\" data-a=\"undo\">वापस लो</button>'");r("e.target.closest('.tabs')","e.target.closest('.tabs,.hop')")
assert "'app'" not in s;open(p,'w').write(s)
p='st/index.html';s=open(p).read()
r('<link rel="stylesheet" href="app.css">','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700&display=swap">\n<link rel="stylesheet" href="theme.css">\n<link rel="stylesheet" href="app.css">');r('<div id="app"></div>','<div id="root"></div>')
open(p,'w').write(s)
