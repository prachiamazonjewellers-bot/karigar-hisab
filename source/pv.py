import re
s=open('sn.py').read().replace("('राहुल को पायल पर रेट डालना है','राहुल को हफ्ते में रैक साफ करना है')","('राहुल को ज़रूरी पायल पर रेट डालना है','राहुल को रैक साफ करना है')")
s=s.replace("g.locator('[data-a=sngo]').first.click()","print('  बटन:',g.inner_text('#dc .psg .on'));g.locator('[data-a=sngo]').first.click()");open('pv2.py','w').write(s)
