import subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
# имя: id, W,H, ax,ay
T={'hut':(0,96,104,46,88),'bakery':(1,104,108,50,92),'cottage':(2,80,92,40,78),'forge':(3,88,84,40,70),'well':(4,44,46,20,34),'oak':(5,88,92,42,74),'tree':(6,40,52,20,44),'tree2':(7,34,42,16,36),'fence':(8,24,16,11,12),'bucket':(9,14,16,6,11),'barrel':(10,20,24,8,17),'grave':(11,20,22,8,15),'grave0':(12,16,16,6,11),'bench':(13,38,18,17,12),'kennel':(14,28,28,11,20),'bowl':(15,14,10,6,6),'hay':(16,44,40,18,28),'cart':(17,56,32,20,20),'post':(18,30,26,10,22),'rocks':(19,30,16,13,10),
'bed':(30,28,56,13,50),'table':(31,40,34,19,27),'stove':(32,42,66,19,58),'shelf':(33,42,38,20,34),'mirror':(34,24,34,11,30),'mirror2':(35,30,34,11,28),'hatch':(36,26,20,12,16),'chest':(37,28,24,13,18),'stool':(38,14,16,6,11)}
J=[];M={}
for n,(i,w,h,ax,ay) in T.items():J.append((n,i,0,-1,w,h,ax,ay));M[n]=[w,h,ax,ay]
P=['knight','sych','marta','tim','hob','iva','lut']
for k,n in enumerate(P):
    for d in range(4):
        for fr in ([-1,0,1,2,3] if k==0 else [-1]):
            a=f'{n}_{d}_{fr+1}';J.append((a,200+k,d,fr,26 if k!=6 else 34,34,12,28));M[a]=[26 if k!=6 else 34,34,12,28]
for d in range(4):
    for fr in range(4):a=f'dog_{d}_{fr}';J.append((a,300,d,fr,24,22,11,16));M[a]=[24,22,11,16]
for fr in range(2):a=f'dogsit_{fr}';J.append((a,300,9,fr,24,22,11,16));M[a]=[24,22,11,16]
def go(j):
    big=j[1]<200;W,H,ax,ay=(160,150,75,125) if big else (48,52,24,42)
    subprocess.run(['./s','s',*map(str,j[1:4]),str(W),str(H),str(ax),str(ay),f'sp/{j[0]}.raw'],check=True)
    b=open(f'sp/{j[0]}.raw','rb').read();rows=[b[y*W:y*W+W] for y in range(H)]
    ys=[y for y in range(H) if any(c!=2 for c in rows[y])];xs=[x for x in range(W) if any(r[x]!=2 for r in rows)]
    x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1
    open(f'sp/{j[0]}.raw','wb').write(b''.join(rows[y][x0:x1] for y in range(y0,y1)));M[j[0]]=[x1-x0,y1-y0,ax-x0,ay-y0]
only=sys.argv[1:]
with ThreadPoolExecutor(2) as e:list(e.map(go,[j for j in J if not only or any(j[0].startswith(o) for o in only)]))
SC=dict(knight=1,sych=1,marta=1,tim=.8,hob=1.1,iva=.92,lut=1)
def paint(n):
    p=n.split('_')
    if p[0] not in SC or p[1]=='1' and p[0]!='knight':return
    w,h,ax,ay=M[n];b=bytearray(open(f'sp/{n}.raw','rb').read());k=p[0];d=int(p[1]);sc=SC[k];bob=[0,0,1,0,1][int(p[2])]
    def px(x,y,c):
        if 0<=x<w and 0<=y<h and b[y*w+x]!=2:b[y*w+x]=c
    ey=round(ay-(1.345 if k=='knight' else 1.25)*16*sc+2.4)-(bob if k=='knight' else 0);sx={0:0,1:0,2:-3,3:3}[d]
    if k=='knight':
        H={0:['..#####..','.#11#10#.','#111#100#','#0000000#','#1000000#','#111#100#','#101#010#','#111#100#','.#11#10#.','..#####..'],
           1:['..#####..','.#11100#.','#1111000#','#0101010#','#1111000#','#1110000#','#1110000#','#1111000#','.#11000#.','..#####..'],
           2:['..#####..','.#11100#.','#1111000#','#0000100#','#0001000#','#1111000#','#0101000#','#1111000#','.#11000#.','..#####..'],
           3:['..#####..','.#01111#.','#0011111#','#0010000#','#0001000#','#0011111#','#0011010#','#0011111#','.#00111#.','..#####..']}[d]
        top=ay-27-bob
        if top<0:b=bytearray([2]*(w*-top))+b;h-=top;ay-=top;top=0;M[n]=[w,h,ax,ay]
        for y in range(top+9):
            for x in range(w):b[y*w+x]=2
        for y,r in enumerate(H):
            for x,c in enumerate(r):
                X=ax-4+x+{0:0,1:0,2:-1,3:1}[d]
                if c!='.' and 0<=X<w:b[(top+y)*w+X]=1 if c=='1' else 0
    else:
        W={'sych':3,'marta':3,'tim':3,'hob':4,'iva':3,'lut':4}[k]
        for y in range(-2 if k!='lut' else -1,4):
            for x in range(-W,W+1):
                if (abs(x)==W and y in(-2,3)):continue
                X=ax+x+(0 if d==0 else sx*1//3*2)
                if d==2 and x>1 or d==3 and x<-1:continue
                px(X,ey+y,1)
        E=[(-2,0),(2,0)] if d==0 else [(sx,0)]
        for x,_ in E:
            if k=='iva':px(ax+x-0,ey,0);px(ax+x+(1 if x>0 else -1),ey,0)
            else:px(ax+x,ey,0);px(ax+x,ey+1,0)
            if k in('hob','lut'):px(ax+x,ey-2,0);px(ax+x+(1 if x>0 else -1),ey-2,0)
        if k=='sych' and d==0:px(ax-3,ey,0);px(ax-2,ey+1,1);px(ax-1,ey,0);px(ax-2,ey-1,0);px(ax-2,ey+1,0);px(ax-2,ey,1)
        if k in('marta','tim') and d==0:px(ax,ey+3,0)
        if k=='hob':
            for x in range(-4,5):
                if d==0:px(ax+x,ey+3,0);px(ax+x,ey+4,0)
    open(f'sp/{n}.raw','wb').write(bytes(b))
for j in J:
    if not only or any(j[0].startswith(o) for o in only):paint(j[0])
json.dump(M,open('meta.json','w'))
