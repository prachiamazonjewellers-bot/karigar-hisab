cd /home/claude && rm -rf pack/public && cp -r cloud/public pack/public && cp cloud/firestore.rules pack/firestore.rules.in && python3 - <<'P'
import subprocess,base64
h=open('/home/claude/setup_head.sh').read().replace('SELF="$1"; shift\n','')
h=h.replace('H="$HOME/prachi-staff"','SELF=$(readlink -f "$0"); H="$HOME/prachi-staff"')
d=subprocess.run(['tar','cz','-C','/home/claude/pack','.'],capture_output=True).stdout
open('/home/claude/prachi-setup.sh','w').write(h+'__DATA__\n'+base64.encodebytes(d).decode())
P
bash -n <(sed '/^__DATA__$/,$d' prachi-setup.sh) && ls -l prachi-setup.sh
