import numpy as np, subprocess, os
from scipy.signal import fftconvolve, butter, sosfilt
SR=44100; rng=np.random.default_rng(7)
os.makedirs('game/music',exist_ok=True); os.makedirs('game/sounds',exist_ok=True)
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def hz(n):
    if isinstance(n,(int,float)): return n
    s=N[n[0]]; r=n[1:]
    if r[0]=='b': s-=1; r=r[1:]
    elif r[0]=='#': s+=1; r=r[1:]
    return 440*2**((s+12*(int(r)+1)-69)/12)
def filt(x,f,k='low',o=2): return sosfilt(butter(o,np.array(f)/(SR/2),k,output='sos'),x)
class Mix:
    def __init__(s,L): s.n=int((L+6)*SR); s.L=np.zeros(s.n); s.R=np.zeros(s.n); s.w=np.zeros(s.n); s.len=L
    def add(s,x,t,g=1,pan=0,rev=.35):
        i=int(t*SR); x=x[:max(0,s.n-i)]; a=(pan+1)*np.pi/4
        s.L[i:i+len(x)]+=x*g*np.cos(a)*1.2; s.R[i:i+len(x)]+=x*g*np.sin(a)*1.2; s.w[i:i+len(x)]+=x*g*rev
    def save(s,name,fin=.5,fout=3,peak=.8,rt=3.2):
        m=int(rt*1.3*SR); t=np.arange(m)/SR; out=[]
        for ch,seed in((s.L,1),(s.R,2)):
            r=np.random.default_rng(seed); ir=filt(r.standard_normal(m)*np.exp(-t*6.9/rt),[180,4200],'band'); ir[:int(.018*SR)]=0; ir/=np.sqrt((ir**2).sum())
            out.append(ch+fftconvolve(s.w,ir)[:s.n]*.9)
        x=np.stack(out,1)[:int(s.len*SR)]; x/=np.abs(x).max()/1.15; x=np.tanh(x)*peak/np.tanh(1.15)
        a,b=int(fin*SR),int(fout*SR); x[:a]*=np.linspace(0,1,a)[:,None]**1; x[-b:]*=np.linspace(1,0,b)[:,None]**1.5
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','160k','game/'+name],stdin=subprocess.PIPE); p.communicate(x.astype('<f4').tobytes())
def pluck(n,L=3.5,br=.5,damp=.996):            # лютня
    f=hz(n); P=SR/f; m=int(L*SR); k=int(P); b=rng.uniform(-1,1,k); b=np.convolve(np.concatenate([b,b]),np.ones(3)/3,'same')[:k]*(1-br)+b*br
    pos=int(k*.18); b=b-np.roll(b,pos)*.7
    out=np.empty(m+k); cur=b.copy(); i=0
    while i<m:
        out[i:i+k]=cur; cur=damp*.5*(cur+np.roll(cur,1)); i+=k
    y=out[:m]; t=np.arange(m)/SR
    y=np.interp(np.arange(m)*(k/P)*1.0,np.arange(m),y) if k/P<=1 else y
    return y*np.minimum(1,(L-t)/.3)*.6
def pad(n,L,at=1.6,re=2.2,br=900,vib=.0025):     # струнные
    f=hz(n); m=int((L+re)*SR); t=np.arange(m)/SR; y=np.zeros(m)
    for d in(-.0035,.0,.0041):
        ph=2*np.pi*np.cumsum(f*(1+d+vib*np.sin(2*np.pi*(4.7+d*90)*t+d*900)*np.clip(t/2,0,1)))/SR+rng.uniform(0,6)
        for h in range(1,12):
            if f*h>5000:break
            y+=np.sin(ph*h)/h**1.15*np.exp(-(f*h/br)**1.1*.7)
    e=np.minimum(1,t/at)**1.3*np.where(t>L,np.exp(-(t-L)*3/re),1); return y*e*.22
def voice(n,L,at=1.2,re=1.6):                    # хор «а»
    f=hz(n); m=int((L+re)*SR); t=np.arange(m)/SR; y=np.zeros(m)
    for d in(-.006,-.002,.003,.007):
        ph=2*np.pi*np.cumsum(f*(1+d+.005*np.sin(2*np.pi*(5+d*60)*t+d*999)*np.clip(t/1.5,0,1)))/SR+rng.uniform(0,6)
        for h in range(1,18):
            q=f*h
            if q>4200:break
            a=sum(g*np.exp(-((q-c)/w)**2) for c,w,g in((620,130,1),(1050,150,.55),(2600,260,.16)))+.12/h
            y+=np.sin(ph*h)*a
    e=np.minimum(1,t/at)**1.4*np.where(t>L,np.exp(-(t-L)*3/re),1); return y*e*.13
def piano(n,L=5,v=1):
    f=hz(n); m=int(L*SR); t=np.arange(m)/SR; y=np.zeros(m)
    for h in range(1,14):
        q=f*h*np.sqrt(1+.0004*h*h)
        if q>7000:break
        for d in(-.0006,.0007): y+=np.sin(2*np.pi*q*(1+d)*t+h)*np.exp(-t*(.55+.30*h*(f/260)**.5))/h**(1.45-.25*v)
    return filt(y*np.minimum(1,t/.004)*np.minimum(1,(L-t)/.4),2600)*.28*v
def bell(n,L=5):
    f=hz(n); m=int(L*SR); t=np.arange(m)/SR
    return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d) for r,a,d in((1,1,1.1),(2.0,.45,1.8),(3.01,.22,2.8),(5.4,.12,5),(8.9,.05,9)))*np.minimum(1,t/.003)*np.minimum(1,(L-t)/.4)*.3
def drum(f=95,L=.7,snr=.25):
    m=int(L*SR); t=np.arange(m)/SR; y=np.sin(2*np.pi*(f*t+f*.35*(1-np.exp(-t*28))/28*6))*np.exp(-t*9)
    return (y+snr*filt(rng.standard_normal(m),[900,5200],'band')*np.exp(-t*24)*2.2)*.8
def noise(L,lo,hi,lfo=.13):
    m=int(L*SR); t=np.arange(m)/SR; x=filt(rng.standard_normal(m),[lo,hi],'band'); g=.55+.45*np.sin(2*np.pi*lfo*t+1)*np.sin(2*np.pi*lfo*.37*t); return x*g
# ---- тема: восемь тактов, ре дорийский, 3/4
TH=[('D4',2),('F4',1),('A4',2),('G4',1),('F4',1),('E4',1),('F4',1),('D4',3),('F4',2),('A4',1),('C5',2),('B4',1),('A4',3),('A4',3)]
TH2=[('A4',2),('C5',1),('D5',2),('C5',1),('B4',1),('A4',1),('G4',1),('A4',3),('F4',2),('G4',1),('E4',2),('C4',1),('D4',3),('D4',3)]
def melody(M,S,t0,beat,ins,g=1,pan=0,rev=.4,oct=1,stretch=1):
    t=t0
    for n,b in S:
        f=hz(n)*oct; M.add(ins(f,b*beat*stretch),t,g,pan,rev); t+=b*beat
    return t
# 1. Вельмар, 66 с: лютня, скрипки, лёгкий бубен
def m1():
    M=Mix(66); b=.46; bar=3*b
    H=[['D3','A3','D4'],['D3','A3','F4'],['G2','D3','B3'],['D3','A3','F4'],['F2','C3','A3'],['C3','G3','E4'],['A2','E3','C4'],['A2','E3','C#4']]
    H2=[['F2','C3','A3'],['G2','D3','B3'],['G2','D3','B3'],['A2','E3','C4'],['F2','C3','A3'],['C3','G3','E4'],['D3','A3','D4'],['D3','A3','F4']]
    t=.3
    for k in range(6):
        A=H if k%2==0 else H2
        for i,ch in enumerate(A):
            s=t+(k*8+i)*bar
            if s>62:break
            for j,(o,n) in enumerate(((0,ch[0]),(.5,ch[1]),(1,ch[2]),(1.5,ch[1]),(2,ch[2]),(2.5,ch[1]))): M.add(pluck(n,2.6,.4),s+o*b+rng.uniform(0,.008),.55*(1.25 if j==0 else .8),-.35,.25)
            if k>=1:
                M.add(drum(130,.3,.15),s,.16,.1,.3)
                for o in(1,2): M.add(filt(rng.standard_normal(4000),[5000,9000],'band')*np.exp(-np.arange(4000)/700),s+o*b,.10,.3,.3)
            if k>=2 :
                for n in ch: M.add(pad(hz(n)*(2 if n[-1]=='2' else 1),bar*.95,.35,.9,1100),s,.17,.25,.5)
        s=t+k*8*bar
        if k in(1,3) or k==5: pass
        if k==1: melody(M,TH2,s,b,lambda f,L:pluck(f,3,.6),.75,.3,.4)
        if k==0 : melody(M,TH[:8],s+4*0,b,lambda f,L:pluck(f*1,3,.6),.55,.3,.4)
        if k==2: melody(M,TH,s,b,lambda f,L:pad(f,L*.92,.12,.5,2400,.004),.55,.3,.5); melody(M,TH,s,b,lambda f,L:pluck(f*2,2.5,.6),.35,.45,.4)
        if k==3: melody(M,TH2,s,b,lambda f,L:pad(f,L*.92,.12,.5,2400,.004),.6,.3,.5); melody(M,TH2,s,b,lambda f,L:voice(f,L*.9,.2,.6),.35,-.2,.6)
        if k==4: melody(M,TH,s,b,lambda f,L:pluck(f,3,.6),.6,.3,.45)
    M.save('music/1-velmar.mp3',fin=.05,fout=4)
# 2. Кража, 100 с: гул, хор, тема разваливается
def m2():
    M=Mix(100)
    for n,g in(('D1',.9),('A1',.5),('D2',.5)): M.add(pad(n,98,6,3,500),0,g,0,.4)
    for i,(n) in enumerate(['A5','F5','D5','A4']): M.add(bell(n,6),2+i*3.6,.35,.2-.1*i,.9)
    CH=[('D3','A3','F4'),('D3','Bb3','F4'),('C3','G3','Eb4'),('A2','E3','C4')]
    for i in range(6): # подъём 18-46 с
        c=CH[i%4] if i<4 else [('Bb2','F3','D4'),('A2','E3','C#4')][i-4]
        for j,n in enumerate(c): M.add(voice(n,4.6,1.6,2),18+i*4.6,.35+.10*i,-.4+.4*j,.7); M.add(pad(hz(n)*(2 if i>2 else 1),4.6,1.5,2,1300),18+i*4.6,.15+.10*i,.4-.4*j,.6)
    m=int(27*SR); t=np.arange(m)/SR; tr=filt(rng.standard_normal(m),[200,1500],'band')*(t/27)**2*(.6+.4*np.sin(2*np.pi*(3+t*.35)*t)); M.add(tr,18.5,.8,0,.6)
    for i in range(22): M.add(drum(48,1.1,0),18+27*(1-(1-i/22)**1.5),.25+.022*i,0,.3)
    M.add(drum(36,3,.1)*1.2,45.8,1.1,0,.9)
    # после: осколки темы, всё реже
    frag=[(48,'D4'),(49.6,'F4'),(51.2,'A4'),(55.5,'G4'),(57.4,'F4'),(59.6,'E4'),(64.5,'F4'),(67.5,'D4'),(72.5,'A3'),(77,'D4'),(81,'F4'),(87,'E4')]
    for i,(s,n) in enumerate(frag): M.add(piano(n,6,.8),s,.75-.02*i,.15*(-1)**i,.8)
    for i,(c,s) in enumerate(((('D3','A3'),47),(('Bb2','F3'),55),(('G2','D3'),63.5),(('A2','E3'),72),(('D3','F3'),80))):
        for n in c: M.add(pad(n,7,2,3,700),s,.42,-.2,.6)
    M.add(noise(50,300,900,.09)*np.minimum(1,np.arange(int(50*SR))/SR/8),50,.12,0,.5)
    M.save('music/2-krazha.mp3',fin=1.5,fout=5,rt=4.5)
# 3. Пепел, 128 с: барабан, фортепиано, виолончель
def m3():
    M=Mix(128); b=.92
    pat=[0,1,1.5,2]; T=0; k=0
    while 13+k*4*b<120:
        s=13+k*4*b; g=.20+.22*min(1,max(0,(s-20)/50))
        if not 82<s<92:
            for j,o in enumerate(pat): M.add(drum(88,.8,.35),s+o*b,g*(1.2 if j==0 else .75),.45*np.sin(k*.4),.75)
        k+=1
    for n,g in(('D1',.55),('D2',.4)): M.add(pad(n,122,8,4,450),0,g,0,.4)
    B=[('D2','A3','F4'),('Bb1','F3','D4'),('F2','C4','A3'),('C2','G3','E4'),('G1','D3','Bb3'),('D2','A3','F4'),('A1','E3','C4'),('A1','E3','C#4')]
    for r in range(4):
        for i,c in enumerate(B):
            s=20+(r*8+i)*4*b*.86
            if s>118:break
            if r>=1:
                for j,n in enumerate(c): M.add(pad(n,3.0*b,1.0,1.8,900),s,.33,-.3+.3*j,.55)
            for j,n in enumerate((c[0],c[1],c[2],c[1])): M.add(piano(hz(n)*(1 if j else 2),4.5,.7),s+j*b*.86,.38,-.2,.6)
    mel=[(24,'A4',2),(26.5,'G4',1),(28,'F4',2.5),(31.5,'E4',2),(34,'D4',3),(41,'F4',2),(43.5,'A4',1),(45,'C5',3),(49,'Bb4',1.5),(51,'A4',3)]
    for s,n,L in mel: M.add(pad(hz(n)/2,L,.5,1.2,1700,.005),s,.75,.25,.6)
    for s,n,L in mel: M.add(pad(hz(n),L,.5,1.2,2000,.005),s+31,.55,.3,.6); M.add(voice(n,L,.6,1.5),s+31,.35,-.3,.7)
    # колодец ~82 c: второй голос, низко и чуть позже
    for s,n in((82,'D4'),(83.4,'F4'),(84.8,'A4'),(87,'G#4')): M.add(piano(n,5,.8),s,.6,.3,.8); M.add(piano(hz(n)/2,6,.8),s+.55,.6,-.5,.9)
    M.add(pad('Eb2',7,2,3,700),86,.7,-.3,.6)
    M.save('music/3-pepel.mp3',fin=1,fout=6,rt=3.8)
# 4. Лепесток, 74 с: колокольчик, хор, тема целиком
def m4():
    M=Mix(74); b=.62; bar=3*b
    for i,n in enumerate(['D5','F5','A5','D6']): M.add(bell(n,6),.6+i*.42,.6,-.3+.2*i,.9)
    H=[['D3','A3','F4'],['D3','A3','F4'],['G2','D4','B3'],['D3','A3','F4'],['F2','C4','A3'],['C3','G3','E4'],['A2','E3','C4'],['A2','E3','C4']]
    H2=[['F2','C4','A3'],['G2','D4','B3'],['G2','D4','B3'],['A2','E3','C4'],['Bb2','F3','D4'],['C3','G3','E4'],['D3','A3','F#4'],['D3','A3','F#4']]
    t=5
    for k,A in enumerate((H,H2,H,H2)):
        for i,c in enumerate(A):
            s=t+(k*8+i)*bar
            if s>62:break
            g=(.5,.85,.45,.55)[k]
            for j,n in enumerate(c): M.add(pad(n,bar*.96,.8,1.6,1300),s,.36*g,-.35+.35*j,.55)
            if k==1:
                for j,n in enumerate(c): M.add(voice(n,bar*.96,.7,1.4),s,.33,.35-.35*j,.7)
            for j,o in enumerate((0,.5,1,1.5,2,2.5)): M.add(pluck(hz(c[(0,1,2,1,2,1)[j]])*(1 if j else 1),3,.4),s+o*b,.34*(1 if k!=1 else 1.2),-.3,.4)
    melody(M,TH,t,b,lambda f,L:bell(f*2,4),.55,.25,.8)
    melody(M,TH2,t+8*bar,b,lambda f,L:pad(f*1,L*.95,.2,.8,2600,.005),.75,.2,.6); melody(M,TH2,t+8*bar,b,lambda f,L:bell(f*2,4),.4,.3,.8)
    melody(M,TH[:8],t+16*bar,b,lambda f,L:pluck(f,3.5,.5),.75,.2,.5)
    melody(M,TH2[6:12],t+20*bar+1.2,b*1.25,lambda f,L:pluck(f,3.5,.5),.65,.2,.5)
    for j,n in enumerate(('D2','A2','D3','A3','F#4')): M.add(pad(n,6,1,3,1300),64.2,.5,-.4+.2*j,.7); M.add(voice(n,5,1,2.5),64.2,.3 if j>1 else 0,.4-.2*j,.8)
    for i,n in enumerate(('D5','A5','F#5','D6')): M.add(bell(n,7),64.4+i*.45,.6,.3-.2*i,.9)
    M.save('music/4-lepestok.mp3',fin=.02,fout=3,rt=4.2)
def sfx():
    def S(name,L,parts,**k):
        M=Mix(L)
        for p in parts: M.add(*p)
        M.save('sounds/'+name+'.mp3',**{**dict(fin=.005,fout=.3,rt=1.6),**k})
    S('drum',3.4,[(drum(105,.7,.55),t,g,0,.8) for t,g in((0,1),(.42,.6),(.63,.6),(.84,.9),(1.68,.8))],peak=.7,rt=2.6,fout=1.2)
    w=noise(16,180,700,.12)+.5*noise(16,700,1600,.19); n=int(3*SR); L=w[:-n].copy(); L[:n]=L[:n]*np.linspace(0,1,n)**.5+w[-n:]*np.linspace(1,0,n)**.5
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k','game/sounds/wind.mp3'],stdin=subprocess.PIPE); p.communicate((L/np.abs(L).max()*.6).astype('<f4').tobytes())
    st=lambda f:filt(rng.standard_normal(int(.22*SR)),[f,2600],'band')*np.exp(-np.arange(int(.22*SR))/SR*22)
    S('step',.8,[(st(300),0,1,0,.12),(drum(62,.25,0),0,.8,0,.1),(filt(rng.standard_normal(3000),[4000,9000],'band')*np.exp(-np.arange(3000)/500),.05,.35,.2,.3)],peak=.6,rt=.6)
    S('chime',5,[(bell('D6',5),0,1,0,.9),(bell('A6',5),.11,.6,.3,.9),(bell('F6',5),.24,.5,-.3,.9)],peak=.6,rt=3.5,fout=1.5)
    m=int(1.5*SR); t=np.arange(m)/SR; cr=np.sign(np.sin(2*np.pi*np.cumsum(70+55*np.sin(2*np.pi*.62*t)+12*np.sin(2*np.pi*7*t))/SR)); cr=filt(cr,[500,2300],'band')*np.sin(np.pi*t/1.5)**1.5
    S('creak',2.2,[(cr,0,1,.2,.35)],peak=.35,rt=1)
    m=int(.5*SR); t=np.arange(m)/SR; dr=np.sin(2*np.pi*np.cumsum(620+900*t*3)/SR)*np.exp(-t*22)
    S('drop',3,[(dr,0,1,0,1),(dr*.4,.33,1,.4,1)],peak=.5,rt=2.8,fout=1)
    S('hit',4,[(drum(46,2.2,.05),0,1,0,.9),(pad('D2',.3,.02,1.5,500),0,.8,0,.6)],peak=.75,rt=3.5,fout=1.5)
    m=int(12*SR); f=noise(12,120,500,.3)*.35
    for i in range(170):
        k=int(rng.uniform(0,m-3000)); q=rng.integers(200,1600); f[k:k+q]+=filt(rng.standard_normal(q),[1200,7000],'band')*np.exp(-np.arange(q)/q*6)*rng.uniform(.4,2.4)
    n=SR; L=f[:-n].copy(); L[:n]=L[:n]*np.linspace(0,1,n)+f[-n:]*np.linspace(1,0,n)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k','game/sounds/fire.mp3'],stdin=subprocess.PIPE); p.communicate((L/np.abs(L).max()*.6).astype('<f4').tobytes())
for f in(m1,m2,m3,m4,sfx): f(); print(f.__name__,flush=True)
