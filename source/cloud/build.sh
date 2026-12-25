cd /home/claude && cat > cloud/b.mjs <<'P'
import {build} from '/home/claude/w/node_modules/esbuild/lib/main.js';
await build({entryPoints:['/home/claude/st/js/app.js'],bundle:true,minify:true,format:'iife',charset:'utf8',target:'es2020',outfile:'/home/claude/cloud/b.js',logLevel:'warning',nodePaths:['/home/claude/fb/node_modules'],legalComments:'none',plugins:[{name:'c',setup(b){b.onResolve({filter:/^re2js$/},()=>({path:'re2',namespace:'st'}));b.onLoad({filter:/.*/,namespace:'st'},()=>({contents:'export const RE2JS={compile(){throw Error("re2")}}'}));b.onResolve({filter:/\/cloud\.js$/},()=>({path:'/home/claude/cloud/cloud.js'}))}}]});
P
node cloud/b.mjs && python3 - <<'P'
import sys;sys.path.insert(0,'/home/claude');from lean import lean
R=lambda f:open('/home/claude/'+f).read()
import re;s=re.sub(r'<meta name="claude:search"[^>]*>\n','',R('st/index.html'));import subprocess;subprocess.run(['node','/home/claude/cloud/css.mjs'],check=True);js=R('cloud/b.js').replace('</script','<\\/script')
for a,b in [('<link rel="stylesheet" href="theme.css">\n',''),('<link rel="stylesheet" href="app.css">','<style>'+lean()+'</style>'),('<script type="module" src="js/app.js"></script>','<script>\n'+js+'\n</script>'),('</head>','<meta name="robots" content="noindex">\n<meta name="theme-color" content="#eef2fd">\n<link rel="icon" href="/icon.png">\n<link rel="apple-touch-icon" href="/icon.png">\n</head>')]:
    assert s.count(a)==1,a;s=s.replace(a,b)
import os;os.makedirs('/home/claude/cloud/public',exist_ok=True);open('/home/claude/cloud/public/app.html','w').write(s);print(len(s))
open('/home/claude/cloud/public/index.html','w').write(R('cloud/loader.html'))
P
