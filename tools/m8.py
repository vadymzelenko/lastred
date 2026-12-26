from mus import *

def abbey(): # монастырь: далёкий хор, колокола, пустой двор
    M=Mix(92)
    C=[('D2','A2','F3'),('C2','G2','E3'),('Bb1','F2','D3'),('A1','E2','C3'),('D2','A2','F3'),('G1','D2','Bb2'),('A1','E2','C#3'),('D2','A2','D3')]
    for i,c in enumerate(C):
        s=i*11
        for j,n in enumerate(c): M.add(pad(n,10,2.6,3,560),s,.36,-.3+.3*j,.7)
        if i%2 or i>3:
            for j,n in enumerate(c[1:]): M.add(voice(hz(n)*2,7.5,2.4,3),s+1.5,.17,.4-.7*j,1.2)
    mel=[('D4',0,3),('F4',3.4,2),('E4',5.6,2),('C4',11,3),('E4',14.6,2),('D4',22,4),('F4',26.8,2),('A4',29.2,4),('G4',33.6,2.5),('F4',44,3),('A4',47.4,3),('Bb4',55,3),('A4',58.4,2),('G4',60.8,2.4),('E4',66,4),('D4',77,5)]
    for n,t,L in mel: M.add(voice(n,L,.7,2),t+1,.27,.15,1.3); M.add(pluck(hz(n)*2,3.5,.35),t+1,.16,-.4,.9)
    for t,n in((8,'D3'),(8.9,'D3'),(39,'D3'),(39.9,'F3'),(72,'D3'),(73,'A2')): M.add(bell(n,8),t,.20,.55,1.6)
    M.add(noise(92,250,1100,.06)*.05,0,1,0,.4)
    M.save('music/9-monastyr.mp3',fin=1.5,fout=4,peak=.62,rt=5)
def dye(): # красильня: капли, тёплые струны, шесть голосов входят по одному
    b=.5;bar=4*b;n=44;M=Mix(n*bar)
    C=[['D2','A2','F3','A3'],['Bb1','F2','D3','A3'],['F2','C3','A3','C4'],['C2','G2','E3','G3'],['D2','A2','F3','A3'],['G1','D2','Bb2','F3'],['A1','E2','C3','G3'],['A1','E2','C#3','E3']]
    top=['A4','F4','C5','G4','A4','Bb4','G4','E4'];hi=['D5','D5','E5','E5','F5','F5','E5','C#5']
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        M.add(pluck(c[0],3,.3),s,.46,-.1,.4)
        for j,o in enumerate((1,1.5,2.5,3,3.5)): M.add(pluck(c[(1,2,3,2,1)[j]],2,.45),s+o*b,.22,.35 if j&1 else -.35,.5)
        if k>=1: 
            for q,m in enumerate(c[1:]): M.add(pad(m,bar*.95,.7,1.4,760),s,.13,-.4+.4*q,.6)
        if k in(2,3,4): M.add(voice(top[i%8],bar*.85,.6,1.4),s,.18,.2,1)
        if k in(1,3,4): M.add(bell(hi[i%8],3.5),s+b,.12,-.3,1)
        if k in(3,4) and i%2==0: M.add(bell(hz(hi[(i+3)%8])*2,3),s+2.5*b,.06,.6,1.2)
        for z in range(2):
            if rng.random()<.5:
                m=int(.22*SR);t=np.arange(m)/SR;f=rng.uniform(700,1500);M.add(np.sin(2*np.pi*np.cumsum(f+f*1.6*t*4)/SR)*np.exp(-t*30)*.5,s+rng.uniform(0,bar),.14,rng.uniform(-.8,.8),1.6)
    M.save('music/10-krasilnya.mp3',fin=.02,fout=.05,peak=.64,rt=3.2)
def S(x,name,peak=.7):
    x=x/np.abs(x).max()*peak;p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k','game/sounds/'+name],stdin=subprocess.PIPE);p.communicate(x.astype('<f4').tobytes())

def fx():
    m=int(5*SR);t=np.arange(m)/SR;y=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((98,1,.5),(196,.8,.7),(233,.6,.9),(294,.5,1.1),(392,.5,1.4),(523,.25,2.2),(790,.15,4),(1180,.08,7)));y+=filt(rng.standard_normal(m),[900,4000],'band')*np.exp(-t*60)*.6;y*=np.minimum(1,(5-t)/1);S(y,'bell.mp3',.75)
    m=int(1.1*SR);t=np.arange(m)/SR;y=filt(rng.standard_normal(m),[300,2600],'band')*np.sin(np.pi*t/1.1)**1.2*(.6+.4*np.sin(2*np.pi*11*t+3*np.sin(2*np.pi*3*t)))
    for i in range(9):
        k=int(.12*SR);u=np.arange(k)/SR;f=rng.uniform(400,1100);a=int(rng.uniform(0,.9)*SR);y[a:a+k]+=np.sin(2*np.pi*(f*u+f*3*u*u))*np.exp(-u*30)*.5
    S(y,'water.mp3',.5)
abbey();dye();fx()
