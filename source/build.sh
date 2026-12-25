cd /home/claude && w/node_modules/.bin/esbuild st/js/app.js --bundle --format=iife --charset=utf8 --outfile=b.js --log-level=warning && python3 - <<'P'
import sys;sys.path.insert(0,'/home/claude');from lean import lean
R=lambda f:open('/home/claude/'+f).read()
s=R('st/index.html');js=R('b.js').replace('</script','<\\/script')
for a,b in [('<link rel="stylesheet" href="theme.css">\n',''),('<link rel="stylesheet" href="app.css">','<style>'+lean()+'</style>'),('<script type="module" src="js/app.js"></script>','<script>\n'+js+'\n</script>')]:
    assert s.count(a)==1,a;s=s.replace(a,b)
open('/home/claude/prachi-staff-task.html','w').write(s)
P
