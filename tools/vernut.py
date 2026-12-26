# графика глав 1-2 прежняя; чище только катсцены главы 3, сцена pair и вечер
import json,re,glob,io,base64
from PIL import Image
def strip(fs,mix=None):
    R=[]
    for f in fs:
        r=open(f,'rb').read()
        if mix:r=open(f.replace('q3/','q/'),'rb').read()[:128*mix]+r[128*mix:]
        R.append(r)
    r=b''.join(R);m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255,128])+bytes(253)))
    if 2 not in r:m=m.convert('1',dither=0)
    b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
def put(fn,d):
    s=open(fn).read()
    for n,(i,mix) in d.items():
        fs=sorted(glob.glob(f'q3/m/{i}_*.raw'));assert len(fs)==24
        s,k=re.subn(r'"%s": \[\d+, "[^"]+"\]'%n,lambda _:'"%s": '%n+json.dumps(strip(fs,mix)),s);assert k==1,(n,k)
    open(fn,'w').write(s)
put('game/art2.js',{'pair':(4,29)})
put('game/art3.js',{n:(i+10,None) for i,n in enumerate(['abbey','bell','vats','girl','lesson','dno','izba','hands'])})
for fn,a in(('mesta2','if(F.step>=8){if(!dusk)'),('mesta3','if(late()){if(!dk)')):
    p=f'game/{fn}.js';s=open(p).read();i=s.index(a);j=s.index("g.fillRect(-60,-60,780,700)}",i)+len("g.fillRect(-60,-60,780,700)}");s=s[:i]+s[j:];open(p,'w').write(s)
