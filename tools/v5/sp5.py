import subprocess,json,io,base64,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T={'dom1':(140,-1),'dom2':(141,-1),'dom3':(142,-1),'bash':(143,-1),'dvor':(144,-1),'font':(145,-1),'fnr':(146,-1),'stl':(147,-1),'stat':(148,-1),'sten':(149,-1),'vort':(150,-1),'kalit':(151,-1),'resh':(152,-1),'resh1':(153,-1),'lavk':(154,-1),'yash':(155,-1)}
M={};R={}
def go(n):
    i,fr=T[n];W,H,ax,ay=(200,150,85,125) if i!=144 else (240,190,105,150)
    subprocess.run(['./s5','s',str(i),'0',str(fr),str(W),str(H),str(ax),str(ay),f'n/{n}.raw'],check=True);crop(n,W,H,ax,ay)
def crop(n,W,H,ax,ay):
    b=open(f'n/{n}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1;R[n]=b''.join(rows[y][x0:x1] for y in range(y0,y1));M[n]=[x1-x0,y1-y0,ax-x0,ay-y0]
with ThreadPoolExecutor(2) as e:list(e.map(go,T))
SC=dict(dama=1,fonar=1,strazh=1,gosp=1,sonya=.70)
for k,i in(('dama',15),('fonar',16),('strazh',17),('gosp',18),('sonya',19)):
    for d in range(4):
        n=f'{k}_{d}_0';subprocess.run(['./s5','s',str(200+i),str(d),'-1','56','62','26','50',f'n/{n}.raw'],check=True);crop(n,56,62,26,50)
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
            if k in('gosp','strazh') and d==0:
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
B={'gob':(160,104,98,46),'gob1':(161,104,98,46),'fonb':(162,96,88,46),'zerk':(163,100,100,46),'tdv':(164,104,104,46),'port':(165,80,92,46),'okno':(166,70,92,46)}
def gb(n):
    i,w,h,s=B[n];subprocess.run(['./s5','b',str(i),str(w),str(h),str(s),f'n/b_{n}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gb,B))
p2,H2=packit({n:B[n][1:3] for n in B},420);G=Image.new('L',(420,H2),0)
for n in B:G.paste(Image.frombytes('L',B[n][1:3],open(f'n/b_{n}.raw','rb').read()),p2[n])
o=io.BytesIO();G.save(o,'PNG',optimize=True)
json.dump({'at':base64.b64encode(b.getvalue()).decode(),'spr':{n:[*pos[n],*M[n]] for n in M},'bt':base64.b64encode(o.getvalue()).decode(),'bspr':{n:[*p2[n],*B[n][1:3]] for n in B}},open('n/pack.json','w'))
def gp(a):subprocess.run(['./s5','p',str(a[0]),str(a[1]),f'n/p{a[0]}_{a[1]:02d}.raw'],check=True)
PS=(10,11,12,13,14,15,16)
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
for n,x,y in(('dom1',40,110),('dom2',110,110),('dom3',190,110),('bash',290,130),('dvor',420,150),('sten',570,90),('vort',670,110),('kalit',750,90),('font',60,190),('fnr',120,190),('stl',190,190),('stat',270,200),('resh',560,190),('resh1',640,190),('lavk',710,190),('yash',770,190)):put(n,x,y)
x=30
for k in SC:
    for d in range(4):put(f'{k}_{d}_0',x,260);x+=36
S=Image.new('RGB',(1680,1180),(90,90,200));S.paste(V.crop((0,0,840,280)).resize((1680,560),0),(0,0))
S.paste(G.convert('RGB').resize((G.width*2,G.height*2),0),(0,570))
for i,p in enumerate(PS):S.paste(Image.frombytes('L',(128,128),open(f'n/p{p}_00.raw','rb').read().translate(bytes([40,250])+bytes(254))).convert('RGB').resize((192,192),0),(860+i%4*200,570+i//4*200))
S.save('../ui2.png');print(A.size,G.size,len(b.getvalue())//1024,len(o.getvalue())//1024)
