import subprocess,json,io,base64,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T={'br1':(120,-1),'br2':(121,-1),'br3':(122,-1),'fir':(123,-1),'brn':(124,-1),'dupl':(125,-1),'kam':(126,-1),'brevno':(127,-1),'ogon_0':(128,0),'ogon_1':(128,1),'ogon_2':(128,2),'ogon0':(129,-1),'sugrob':(130,-1),'lodka':(131,-1),'pen':(132,-1),'drum':(133,-1),}
M={};R={}
def go(n):
    i,fr=T[n];W,H,ax,ay=(170,150,85,125)
    subprocess.run(['./s4','s',str(i),'0',str(fr),str(W),str(H),str(ax),str(ay),f'n/{n}.raw'],check=True);crop(n,W,H,ax,ay)
def crop(n,W,H,ax,ay):
    b=open(f'n/{n}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1;R[n]=b''.join(rows[y][x0:x1] for y in range(y0,y1));M[n]=[x1-x0,y1-y0,ax-x0,ay-y0]
with ThreadPoolExecutor(2) as e:list(e.map(go,T))
SC=dict(mirk=.66,yan=1,drov=1.12)
for k,i in(('mirk',12),('yan',13),('drov',14)):
    for d in range(4):
        n=f'{k}_{d}_0';subprocess.run(['./s4','s',str(200+i),str(d),'-1','52','56','26','46',f'n/{n}.raw'],check=True);crop(n,52,56,26,46)
        w,h,ax,ay=M[n];b=bytearray(R[n]);sc=SC[k]
        ey=round(ay-1.25*16*sc+2.4);sx={0:0,1:0,2:-3,3:3}[d]
        def px(x,y,c):
            if 0<=x<w and 0<=y<h and b[y*w+x]!=2:b[y*w+x]=c
        if d!=1:
            W=3
            for y in range(-1,3 if k=='mirk' else 4):
                for x in range(-W,W+1):
                    if abs(x)==W and y in(-1,3):continue
                    X=ax+x+(0 if d==0 else sx*1//3*2)
                    if d==2 and x>1 or d==3 and x<-1:continue
                    px(X,ey+y,1)
            for x in([-2,2] if d==0 else [sx]):
                px(ax+x,ey,0);px(ax+x,ey+1,0)
                if k=='drov':px(ax+x,ey-2,0);px(ax+x+(1 if x>0 else -1),ey-2,0)
        R[n]=bytes(b)
        if k=='mirk': # тот же мальчик на плечах: без ног
            cut=ay-7;m=f'mirkr_{d}_0';R[m]=R[n][:w*cut];M[m]=[w,cut,ax,ay-0]
def packit(it,W):
    x=y=h=0;pos={}
    for n,(w,hh) in sorted(it.items(),key=lambda k:-k[1][1]):
        if x+w>W:x=0;y+=h;h=0
        pos[n]=(x,y);x+=w;h=max(h,hh)
    return pos,y+h
pos,H=packit({n:M[n][:2] for n in M},720);A=Image.new('L',(720,H),160)
for n in M:A.paste(Image.frombytes('L',tuple(M[n][:2]),R[n].translate(bytes([0,80,160,240])+bytes(252))),pos[n])
b=io.BytesIO();A.save(b,'PNG',optimize=True)
json.dump({'at':base64.b64encode(b.getvalue()).decode(),'spr':{n:[*pos[n],*M[n]] for n in M}},open('n/pack.json','w'))
def gp(a):subprocess.run(['./s4','p',str(a[0]),str(a[1]),f'n/p{a[0]}_{a[1]:02d}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gp,[(p,f) for p in(7,8,9) for f in range(12 if os.environ.get('ALL') else 1)]))
V=Image.new('RGB',(560,330),(250,250,250))
def put(n,x,y):
    w,h,ax,ay=M[n];b=R[n]
    for j in range(h):
        for i in range(w):
            c=b[j*w+i]
            if c==2 or c==3 and (i+j)&1:continue
            X,Y=x-ax+i,y-ay+j
            if 0<=X<560 and 0<=Y<330:V.putpixel((X,Y),(250,)*3 if c==1 else (40,38,35))
x=40
for n in('br1','br2','br3','fir','brn','dupl'):put(n,x,90);x+=70 if n!='brn' else 90
x=40
for n in('kam','brevno','ogon_0','ogon_1','ogon0','sugrob','lodka','pen','drum'):put(n,x,170);x+=52
x=30
for k in('mirk','mirkr','yan','drov'):
    for d in range(4):put(f'{k}_{d}_0',x,230);x+=32
S=Image.new('RGB',(1680,1000),(90,90,200));S.paste(V.crop((0,0,560,240)).resize((1680,720),0),(0,0))
for i in range(3):S.paste(Image.frombytes('L',(128,128),open(f'n/p{7+i}_00.raw','rb').read().translate(bytes([40,250])+bytes(254))).convert('RGB').resize((256,256),0),(i*262,732))
S.save('../ui2.png');print(A.size,len(b.getvalue())//1024)
