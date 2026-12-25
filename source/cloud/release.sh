# नया रूप सबके phone में: bash cloud/release.sh "क्या बदला"
set -e
cd /home/claude; bash cloud/build.sh; D=/home/claude/karigar-hisab; cd $D
[ "$(git branch --show-current)" = staff-app ] || { echo "गलत branch"; exit 1; }
V=$(date -u +%Y%m%d%H%M%S); mkdir -p release source
ls -t release/app-*.html 2>/dev/null | tail -n +2 | xargs -r rm
cp ../cloud/public/app.html release/app-$V.html
printf '{"v":"%s","file":"app-%s.html","sha256":"%s"}\n' $V $V $(sha256sum release/app-$V.html | cut -d' ' -f1) > release/version.json
rm -rf source; mkdir -p source/cloud; cp -r ../st source/st; cp ../cloud/{cloud.js,loader.html,build.sh,release.sh,pack.sh,firestore.rules,firestore.indexes.json,t.py,t2.py,t3.py} source/cloud/; cp ../*.py source/ 2>/dev/null || true; cp ../mock.js ../build.sh source/; cp -r ../cloud/public/.well-known ../cloud/public/{icon.png,badge.png,sw.js} ../cloud/t4.py source/cloud/
if grep -rlE "65fc6f65|a7fca07b|निखिल|आशीष|storePassword|BEGIN .*PRIVATE" release source | grep -v release.sh; then echo "रुको: कुछ निजी मिला"; exit 1; fi
git add -A; git commit -qm "$1"; git push -q -u origin staff-app; echo "भेजा: $V"
