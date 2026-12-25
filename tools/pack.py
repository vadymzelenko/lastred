import glob,io,base64,json
from PIL import Image
A=[(168,24),(0,36),(96,24),(120,1),(168,24),(180,12),(150,1),(144,1),(96,16),(0,60),(0,32),(144,24),(120,24),(132,24),(150,1),(120,24)]
out=[];tot=0
for s,(n,l) in enumerate(A):
    fr=[open(f'o/{s:02d}_{f:03d}.raw','rb').read() for f in range(n+l)];assert all(len(x)==16384 for x in fr)
    P=[]
    for i in range(0,len(fr),96):
        c=fr[i:i+96];m=Image.frombytes('L',(128,128*len(c)),b''.join(c).translate(bytes([0,255])+bytes(254))).convert('1',dither=0);b=io.BytesIO();m.save(b,'PNG',optimize=True);P.append(base64.b64encode(b.getvalue()).decode())
    out.append(dict(n=n+l,act=n,png=P));k=sum(map(len,P));tot+=k;print(s,n+l,k//1024,'KB')
open('game/art.js','w').write('window.ART='+json.dumps(out)+';\n');print(tot//1024)
