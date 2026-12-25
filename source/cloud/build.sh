cd /home/claude && cat > cloud/b.mjs <<'P'
import {build} from '/home/claude/w/node_modules/esbuild/lib/main.js';
await build({entryPoints:['/home/claude/st/js/app.js'],bundle:true,minify:true,format:'iife',charset:'utf8',target:'es2020',outfile:'/home/claude/cloud/b.js',logLevel:'warning',nodePaths:['/home/claude/fb/node_modules'],plugins:[{name:'c',setup(b){b.onResolve({filter:/\/cloud\.js$/},()=>({path:'/home/claude/cloud/cloud.js'}))}}]});
P
node cloud/b.mjs && python3 - <<'P'
R=lambda f:open('/home/claude/'+f).read()
s=R('st/index.html');js=R('cloud/b.js').replace('</script','<\\/script')
for a,b in [('<link rel="stylesheet" href="theme.css">','<style>\n'+R('st/theme.css')+'\n</style>'),('<link rel="stylesheet" href="app.css">','<style>\n'+R('st/app.css')+'\n</style>'),('<script type="module" src="js/app.js"></script>','<script>\n'+js+'\n</script>'),('</head>','<meta name="robots" content="noindex">\n<meta name="theme-color" content="#eef2fd">\n<link rel="icon" href="/icon.png">\n<link rel="apple-touch-icon" href="/icon.png">\n</head>')]:
    assert s.count(a)==1,a;s=s.replace(a,b)
import os;os.makedirs('/home/claude/cloud/public',exist_ok=True);open('/home/claude/cloud/public/app.html','w').write(s);print(len(s))
open('/home/claude/cloud/public/index.html','w').write(R('cloud/loader.html'))
P
