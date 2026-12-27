import subprocess,json,io,base64,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T={'palat':(170,-1),'znam1':(171,-1),'znam0':(172,-1),'vysh':(173,-1),'sani':(174,-1),'kol':(175,-1),'snegr':(176,-1),'stolb':(177,-1),'barab':(178,-1),'kotel':(179,-1)}
M={};R={}
def go(n):
    i,fr=T[n];W,H,ax,ay=(200,150,85,125) if i!=173 else (200,170,85,145)
    subprocess.run(['./s6','s',str(i),'0',str(fr),str(W),str(H),str(ax),str(ay),f'n/{n}.raw'],check=True);crop(n,W,H,ax,ay)
def crop(n,W,H,ax,ay):
    b=open(f'n/{n}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1;R[n]=b''.join(rows[y][x0:x1] for y in range(y0,y1));M[n]=[x1-x0,y1-y0,ax-x0,ay-y0]
with ThreadPoolExecutor(2) as e:list(e.map(go,T))
SC=dict(znam=1,ilva=1)
for k,i in(('znam',21),('ilva',10)):
    for d in range(4):
        n=f'{k}_{d}_0';subprocess.run(['./s6','s',str(200+i),str(d),'-1','56','62','26','50',f'n/{n}.raw'],check=True);crop(n,56,62,26,50)
        w,h,ax,ay=M[n];b=bytearray(R[n]);sc=SC[k]
        ey=round(ay-1.25*16*sc+2.4);sx={0:0,1:0,2:-3,3:3}[d]
        def px(x,y,c):
            if 0<=x<w and 0<=y<h and b[y*w+x]!=2:b[y*w+x]=c
        if d!=1:
            W=3
            for y in range(-1,3 if k=='sonya' else 4):
                for x in range(-W,W+1):
                    if abs(x)==W and y in(-1,3):continue
                    X=ax+x+(0 if d==0 else sx*1//3*2)
                    if d==2 and x>1 or d==3 and x<-1:continue
                    px(X,ey+y,1)
            for x in([-2,2] if d==0 else [sx]):
                px(ax+x,ey,0);px(ax+x,ey+1,0)
            if k=='znam' and d==0:
                for x in(-2,-1,0,1,2):px(ax+x,ey+3,0)
        R[n]=bytes(b)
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
def gp(a):subprocess.run(['./s6','p',str(a[0]),str(a[1]),f'n/p{a[0]}_{a[1]:02d}.raw'],check=True)
PS=(17,)
with ThreadPoolExecutor(2) as e:list(e.map(gp,[(p,f) for p in PS for f in range(12 if os.environ.get('ALL') else 1)]))
V=Image.new('RGB',(840,400),(250,250,250))
def put(n,x,y):
    w,h,ax,ay=M[n];b=R[n]
    for j in range(h):
        for i in range(w):
            c=b[j*w+i]
            if c==2 or c==3 and (i+j)&1:continue
            X,Y=x-ax+i,y-ay+j
            if 0<=X<840 and 0<=Y<400:V.putpixel((X,Y),(250,)*3 if c==1 else (40,38,35))
for n,x,y in(('palat',50,110),('znam1',130,110),('znam0',200,110),('vysh',290,125),('sani',370,100),('kol',430,100),('snegr',470,100),('stolb',520,100),('barab',560,100),('kotel',610,100)):put(n,x,y)
x=30
for k in SC:
    for d in range(4):put(f'{k}_{d}_0',x,260);x+=36
S=Image.new('RGB',(1680,1180),(90,90,200));S.paste(V.crop((0,0,840,280)).resize((1680,560),0),(0,0))
for i,p in enumerate(PS):S.paste(Image.frombytes('L',(128,128),open(f'n/p{p}_00.raw','rb').read().translate(bytes([40,250])+bytes(254))).convert('RGB').resize((192,192),0),(860+i%4*200,570+i//4*200))
S.save('../ui2.png');print(A.size,len(b.getvalue())//1024)
