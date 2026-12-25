"""बनते समय CSS से वो नियम हटाता है जिनकी class app में कहीं नहीं है। theme.css खुद नहीं बदलती।"""
import re,glob,subprocess
def lean():
    B='/home/claude/st/';code=open(B+'index.html').read()+''.join(open(f).read() for f in glob.glob(B+'js/*.js'));words=set(re.findall(r'[A-Za-z][\w-]*',code))|{'dark','lock','talking'}|{f'k{k}' for k in 'nhbf'}|{f's3{k}' for k in 'nhf'}
    def ok(sel):
        s=re.sub(r':not\([^)]*\)','',sel);return all(x in words for x in re.findall(r'[.#]([A-Za-z][\w-]*)',s)) if ':is(' not in s and ':has(' not in s else True
    def walk(c):
        o='';i=0
        while i<len(c):
            j=c.find('{',i)
            if j<0:break
            h=c[i:j].strip();d=1;k=j+1
            while d:d+={'{':1,'}':-1}.get(c[k],0);k+=1
            b=c[j+1:k-1]
            if h.startswith('@'):o+=h+'{'+(walk(b) if h.startswith(('@media','@supports')) else b)+'}'
            else:
                L=re.split(r',(?![^(\[]*[)\]])',h);L=[x for x in L if ok(x)]
                if L:o+=','.join(L)+'{'+b+'}'
            i=k
        return o
    c='\n'.join(walk(re.sub(r'/\*.*?\*/','',open(B+f).read(),flags=re.S)) for f in ('theme.css','app.css'))
    return subprocess.run(['/home/claude/w/node_modules/.bin/esbuild','--loader=css','--minify','--charset=utf8'],input=c,capture_output=True,text=True,check=True).stdout
if __name__=='__main__':print(len(lean()))
