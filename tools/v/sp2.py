import subprocess,json,io,base64,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
os.makedirs('n',exist_ok=True)
T={'mill':(40,-1),**{f'wings_{i}':(41+i,-1) for i in range(8)},'signs':(49,-1),'chute':(50,-1),'stall':(51,-1),'letters':(52,-1),'sacks':(53,-1),'barrow':(54,-1),'pole':(55,-1),'apple':(56,-1),'horse':(57,-1),'sack':(58,-1),'graves':(60,-1)}
M={};R={}
def go(n):
    i=T[n][0];W,H,ax,ay=(250,230,125,190) if i<49 else (110,110,55,85)
    subprocess.run(['./s2','s',str(i),'0','-1',str(W),str(H),str(ax),str(ay),f'n/{n}.raw'],check=True);crop(n,W,H,ax,ay)
def crop(n,W,H,ax,ay):
    b=open(f'n/{n}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1;R[n]=b''.join(rows[y][x0:x1] for y in range(y0,y1));M[n]=[x1-x0,y1-y0,ax-x0,ay-y0]
with ThreadPoolExecutor(2) as e:list(e.map(go,T))
for d in range(4):
    n=f'roman_{d}_0';subprocess.run(['./s2','s','207',str(d),'-1','48','52','24','42',f'n/{n}.raw'],check=True);crop(n,48,52,24,42)
    w,h,ax,ay=M[n];b=bytearray(R[n])
    HD={0:['..#######..','.#1111111#.','#111111111#','#1#######1#','.#1111111#.','.#1#111#1#.','.#1#111#1#.','.#1111111#.','.#1##1##1#.','.##11111##.','..#######..'],
        1:['..#######..','.#1111111#.','#111111111#','#111111111#','.#1111111#.','.#1111111#.','.#1111111#.','.#1111111#.','.#1111111#.','..#11111#..','...#####...'],
        2:['..#######..','.#1111111#.','#111111111#','#######111#','.#1111#11#.','.#1#11#11#.','.#1#11#11#.','#11111111#.','.##1111#1#.','..#1111##..','..######...']}
    HD[3]=[r[::-1] for r in HD[2]]
    top=0
    for y in range(12):
        for x in range(w):
            if y<11 or b[y*w+x]!=2 and False:b[y*w+x]=2
    for y,r in enumerate(HD[d]):
        for x,c in enumerate(r):
            X=ax-5+x
            if c!='.' and 0<=X<w:b[(top+y+1)*w+X]=1 if c=='1' else 0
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
B={'bsacks':(70,96,84,46),'lever1':(71,64,84,46),'lever2':(72,64,84,46),'mech':(73,92,92,46),'table':(74,104,60,46),'scales':(75,112,92,46),'stairs':(76,66,96,46),'door':(77,78,96,44),'fig1':(78,52,98,46),'fig2':(79,52,98,46),'grate':(80,84,96,46),'peg':(81,60,80,46)}
def gb(n):
    i,w,h,s=B[n];subprocess.run(['./s2','b',str(i),str(w),str(h),str(s),f'n/b_{n}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gb,B))
p2,H2=packit({n:B[n][1:3] for n in B},420);G=Image.new('L',(420,H2),0)
for n in B:G.paste(Image.frombytes('L',B[n][1:3],open(f'n/b_{n}.raw','rb').read()),p2[n])
o=io.BytesIO();G.quantize(16).convert('L').save(o,'PNG',optimize=True) if 0 else G.save(o,'PNG',optimize=True);bt=base64.b64encode(o.getvalue()).decode()
def gp(f):subprocess.run(['./s2','p','5',str(f),f'n/r_{f:02d}.raw'],check=True)
with ThreadPoolExecutor(2) as e:list(e.map(gp,range(12)))
json.dump({'at':at,'spr':{n:[*pos[n],*M[n]] for n in M},'bt':bt,'bspr':{n:[*p2[n],*B[n][1:3]] for n in B}},open('n/pack.json','w'))

V=Image.new('RGB',(560,240),(250,250,250))
def put(n,x,y):
    w,h,ax,ay=M[n];b=R[n]
    for j in range(h):
        for i in range(w):
            c=b[j*w+i]
            if c==2 or c==3 and (i+j)&1:continue
            X,Y=x-ax+i,y-ay+j
            if 0<=X<560 and 0<=Y<240:V.putpixel((X,Y),(250,)*3 if c==1 else (40,38,35))
put('mill',130,200);put('wings_2',130,200)
for i,(n,x,y) in enumerate([('signs',250,90),('chute',310,90),('stall',370,90),('letters',440,80),('sacks',500,80),('barrow',250,160),('pole',310,160),('apple',370,190),('horse',420,150),('sack',460,150),('graves',510,160),('roman_0_0',250,220),('roman_2_0',280,220),('roman_3_0',310,220),('roman_1_0',430,220)]):put(n,x,y)
V.resize((1680,720),0).save('n/map.png')
S=Image.new('RGB',(1460,1180),(90,90,200));z=Image.new('RGB',A.size)
z=A.convert('RGB');S.paste(z.resize((1440,A.size[1]*2),0),(4,4));y=A.size[1]*2+12
S.paste(G.convert('RGB').resize((G.size[0]*2,G.size[1]*2),0),(4,y));S.paste(Image.frombytes('L',(128,128),open('n/r_00.raw','rb').read().translate(bytes([40,250])+bytes(254))).convert('RGB').resize((512,512),0),(880,y))
S=S.crop((0,0,1460,min(1180,y+530)) if y+530<1900 else (0,0,1460,1900));S.save('n/sheet.png');print(A.size,G.size,len(at)//1024,len(bt)//1024)
