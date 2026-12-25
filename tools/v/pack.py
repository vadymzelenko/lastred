import json,io,base64,os
from PIL import Image
os.chdir('/home/claude/k/v')
M=json.load(open('meta.json'));it=sorted(M.items(),key=lambda k:-k[1][1]);W=512;x=y=h=0;pos={}
for n,(w,hh,ax,ay) in it:
    if x+w>W:x=0;y+=h;h=0
    pos[n]=(x,y);x+=w;h=max(h,hh)
A=Image.new('L',(W,y+h),160)
for n,(w,hh,ax,ay) in it:
    A.paste(Image.frombytes('L',(w,hh),open(f'sp/{n}.raw','rb').read().translate(bytes([0,80,160,240])+bytes(252))),pos[n])
b=io.BytesIO();A.save(b,'PNG',optimize=True);at=base64.b64encode(b.getvalue()).decode()
def strip(fs):
    r=b''.join(open(f,'rb').read() for f in fs);m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255])+bytes(254))).convert('1',dither=0);b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
P={n:strip([f'po/{k}_{f:02d}.raw' for f in range(12)]) for k,n in enumerate(['marta','tim','hob','iva','lut'])}
P['sych']=strip([f'../o/15_{f:03d}.raw' for f in range(120,144)]);P['knight']=strip([f'../o/13_{f:03d}.raw' for f in range(132,156)])
P['pro']=strip([f'../o/03_{f:03d}.raw' for f in range(60,120,6)])
open('../game/art1.js','w').write('window.ATLAS='+json.dumps(at)+';\nwindow.SPR='+json.dumps({n:[*pos[n],*M[n]] for n in M})+';\nwindow.PORT='+json.dumps(P)+';\n')
print(A.size,os.path.getsize('../game/art1.js')//1024,'KB')
