import subprocess,json,io,base64,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
os.makedirs('n3',exist_ok=True)
T={'church':(90,-1),'bell':(91,-1),'bed1':(92,-1),'bed2':(93,-1),'bed3':(94,-1),'saint':(96,-1),'slab':(97,-1),'slab2':(98,-1),'cwall':(99,-1),'cross':(100,-1)}
M={};R={}
def go(n):
    i=T[n][0];W,H,ax,ay=(250,230,125,190) if i==90 else (110,110,55,85)
    subprocess.run(['./s3','s',str(i),'0','-1',str(W),str(H),str(ax),str(ay),f'n3/{n}.raw'],check=True);crop(n,W,H,ax,ay)
def crop(n,W,H,ax,ay):
    b=open(f'n3/{n}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1;R[n]=b''.join(rows[y][x0:x1] for y in range(y0,y1));M[n]=[x1-x0,y1-y0,ax-x0,ay-y0]
with ThreadPoolExecutor(2) as e:list(e.map(go,T))
for d in range(4):
    n=f'monk_{d}_0';subprocess.run(['./s3','s','208',str(d),'-1','48','52','24','42',f'n3/{n}.raw'],check=True);crop(n,48,52,24,42)
    w,h,ax,ay=M[n];b=bytearray(R[n])
    HD={0:['....###....','..##111##..','.#1111111#.','.#1#####1#.','#1#11111#1#','#1#1#1#1#1#','#1#1#1#1#1#','#1#11111#1#','#11#111#11#','.#11###11#.','..#######..'],
        1:['....###....','..##111##..','.#1111111#.','.#1111111#.','#111111111#','#111111111#','#111111111#','#111111111#','#111111111#','.#1111111#.','..#######..'],
        2:['....####...','..##1111##.','.#11111111#','.#1###1111#','#1#111#111#','#1#1#1#111#','#1#1#1#111#','#1#111#111#','.#1###1111#','..#111111#.','...######..']}
    HD[3]=[r[::-1] for r in HD[2]]
    for y in range(13):
        for x in range(w):b[y*w+x]=2
    for y,r in enumerate(HD[d]):
        for x,c in enumerate(r):
            X=ax-5+x
            if c!='.' and 0<=X<w:b[(y+2)*w+X]=1 if c=='1' else 0
    R[n]=bytes(b)
def packit(it,W):
    x=y=h=0;pos={}
    for n,(w,hh) in sorted(it.items(),key=lambda k:-k[1][1]):
        if x+w>W:x=0;y+=h;h=0
        pos[n]=(x,y);x+=w;h=max(h,hh)
    return pos,y+h
pos,H=packit({n:M[n][:2] for n in M},720);A=Image.new('L',(720,H),160)
for n in M:A.paste(Image.frombytes('L',tuple(M[n][:2]),R[n].translate(bytes([0,80,160,240])+bytes(252))),pos[n])
b=io.BytesIO();A.save(b,'PNG',optimize=True);at=base64.b64encode(b.getvalue()).decode()
# коридоры
B={'vat':(110,96,88,46),'vat1':(111,96,88,46),'bigvat':(112,120,64,46),'hdoor':(113,96,98,46),'fresco':(114,100,88,46),'fresco1':(115,100,88,46),'shelf':(116,88,90,46)}
def gb(n):
    i,w,h,s=B[n];subprocess.run(['./s3','b',str(i),str(w),str(h),str(s),f'n3/b_{n}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gb,B))
p2,H2=packit({n:B[n][1:3] for n in B},420);G=Image.new('L',(420,H2),0)
for n in B:G.paste(Image.frombytes('L',B[n][1:3],open(f'n3/b_{n}.raw','rb').read()),p2[n])
o=io.BytesIO();G.quantize(16).convert('L').save(o,'PNG',optimize=True) if 0 else G.save(o,'PNG',optimize=True);bt=base64.b64encode(o.getvalue()).decode()
def gp(f):subprocess.run(['./s3','p','6',str(f),f'n3/r_{f:02d}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gp,range(12)))
json.dump({'at':at,'spr':{n:[*pos[n],*M[n]] for n in M},'bt':bt,'bspr':{n:[*p2[n],*B[n][1:3]] for n in B}},open('n3/pack.json','w'))

V=Image.new('RGB',(560,240),(250,250,250))
def put(n,x,y):
    w,h,ax,ay=M[n];b=R[n]
    for j in range(h):
        for i in range(w):
            c=b[j*w+i]
            if c==2 or c==3 and (i+j)&1:continue
            X,Y=x-ax+i,y-ay+j
            if 0<=X<560 and 0<=Y<240:V.putpixel((X,Y),(250,)*3 if c==1 else (40,38,35))
put('church',130,170)
for i,(n,x,y) in enumerate([('bell',250,90),('bed1',330,60),('bed2',330,100),('bed3',330,140),('saint',400,90),('slab',130,205),('slab2',250,200),('cwall',470,90),('cross',430,140),('monk_0_0',330,215),('monk_1_0',360,215),('monk_2_0',390,215),('monk_3_0',420,215),]):put(n,x,y)
V.resize((1680,720),0).save('n3/map.png')
S=Image.new('RGB',(1460,1180),(90,90,200));z=Image.new('RGB',A.size)
z=A.convert('RGB');S.paste(z.resize((1440,A.size[1]*2),0),(4,4));y=A.size[1]*2+12
S.paste(G.convert('RGB').resize((G.size[0]*2,G.size[1]*2),0),(4,y));S.paste(Image.frombytes('L',(128,128),open('n3/r_00.raw','rb').read().translate(bytes([40,250])+bytes(254))).convert('RGB').resize((512,512),0),(880,y))
S=S.crop((0,0,1460,min(1180,y+530)) if y+530<1900 else (0,0,1460,1900));S.save('n3/sheet.png');print(A.size,G.size,len(at)//1024,len(bt)//1024)
