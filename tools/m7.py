from mus import *
def road(): # дорога: редкие струны, далёкий барабан, пустота
    M=Mix(84)
    for i,(a,c) in enumerate((('D2','A2'),('Bb1','F2'),('G1','D2'),('A1','E2'),('D2','A2'),('F1','C2'),('Bb1','F2'),('D2','A2'))):
        s=i*10.2; M.add(pad(a,9.6,2.4,3,520),s,.5,-.2,.7); M.add(pad(c,9.4,3,3,620),s+.4,.30,.3,.8)
    mel=[('A4',0),('C5',2.6),('D5',4.0),('A4',10.2),('G4',12.6),('F4',14.4),('D4',20.6),('F4',23),('G4',25),('E4',30.8),('A4',41),('C5',43.4),('E5',45),('D5',46.6),('C5',51.4),('A4',54),('F4',61.6),('G4',64),('F4',66),('D4',72)]
    for n,t in mel: M.add(piano(n,6,.7),t+1.5,.42,rng.uniform(-.3,.3),1.1)
    for n,t in mel[::3]: M.add(voice(hz(n)/2,3.6,1.5,2.4),t+2,.20,.1,1.2)
    for i in range(7): M.add(bell(['D6','A5','F5','C6'][i%4],5),6+i*11.3,.10,rng.uniform(-.7,.7),1.3)
    M.add(noise(84,300,1400,.07)*.05,0,1,0,.4)
    M.save('music/7-doroga.mp3',fin=1.5,fout=4,peak=.62,rt=4.6)
def knock(f=320,L=.18):
    m=int(L*SR);t=np.arange(m)/SR;return (np.sin(2*np.pi*f*t)*np.exp(-t*42)+.6*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*70)+.5*filt(rng.standard_normal(m),[800,5000],'band')*np.exp(-t*130))*.6
def mill(): # мельница: дерево стучит на три, камень гудит, мелодия ходит по кругу
    b=.44;bar=3*b;n=66;M=Mix(n*bar)
    C=[['D2','D3','A3','F4'],['D2','D3','A3','E4'],['Bb1','D3','F3','D4'],['A1','C#3','G3','E4'],['D2','D3','A3','F4'],['G1','D3','Bb3','G4'],['A1','E3','A3','E4'],['D2','D3','A3','D4']]
    mel=['D5','F5','E5','D5','A4','Bb4','C#5','D5']; mel2=[('A4','G4'),('F4','G4'),('Bb4','A4'),('G4','E4'),('A4','D5'),('C5','Bb4'),('A4','C#5'),('D5','D5')]
    m=int(n*bar*SR);t=np.arange(m)/SR;g=filt(rng.standard_normal(m),[60,420],'band')*(.55+.45*np.sin(2*np.pi*t/bar/2));M.add(g*.45,0,1,0,.15)
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        M.add(knock(190,.22),s,.62,-.15,.3);M.add(knock(410),s+b,.24,.35,.3);M.add(knock(360),s+2*b,.24,.2,.3)
        if i%2: M.add(knock(620,.1),s+2.5*b,.16,-.5,.4)
        M.add(pluck(c[0],2.4,.3),s,.55,-.1,.3)
        for j,o in enumerate((.5,1,1.5,2,2.5)): M.add(pluck(c[(1,2,3,2,1)[j]],1.7,.45),s+o*b+rng.uniform(0,.01),.26,.3 if j&1 else -.35,.35)
        if k in(1,3,5,7): M.add(bell(mel[i%8],3.5),s,.17,.25,.8)
        if k in(2,3,6,7):
            for q,nn in enumerate(mel2[i%8]): M.add(pad(nn,bar*.48,.12,.7,1500,.004),s+q*bar/2,.26,-.1,.6)
        if k>=4:
            for q,nn in enumerate(c[1:]): M.add(pad(nn,bar*.95,.6,1.2,800),s,.10,-.4+.4*q,.6)
    M.save('music/8-melnitsa.mp3',fin=.02,fout=.05,peak=.66,rt=2.4)
def S(x,name,peak=.7):
    x=x/np.abs(x).max()*peak;p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','96k','game/sounds/'+name],stdin=subprocess.PIPE);p.communicate(x.astype('<f4').tobytes())
def fx():
    m=int(2.4*SR);t=np.arange(m)/SR;e=np.minimum(1,t/.25)*np.minimum(1,(2.4-t)/.9);S(filt(rng.standard_normal(m),[70,900],'band')*(.6+.4*np.sin(2*np.pi*3.1*t))*e+.35*filt(rng.standard_normal(m),[1500,5200],'band')*(rng.random(m)>.985)*e*3,'grind.mp3')
    x=np.zeros(int(.7*SR))
    for i,(o,f) in enumerate(((0,300),(.11,340),(.2,310),(.33,170))): k=knock(f,.25);a=int(o*SR);x[a:a+len(k)]+=k*(1 if i<3 else 1.7);k2=bell(f*6,.25)*.35;x[a:a+len(k2)]+=k2
    S(x,'gear.mp3')
    m=int(.35*SR);t=np.arange(m)/SR;S(filt(rng.standard_normal(m),[1800,9000],'band')*np.exp(-t*11)*(.5+.5*np.sin(2*np.pi*19*t)**2)*np.minimum(1,t/.02),'paper.mp3',.5)
    m=int(.45*SR);t=np.arange(m)/SR;S(filt(rng.standard_normal(m),[120,1300],'band')*np.minimum(1,t/.05)*np.exp(-t*8)+.5*np.sin(2*np.pi*85*t)*np.exp(-((t-.3)/.05)**2),'sack.mp3',.6)
    m=int(.5*SR);t=np.arange(m)/SR;S(filt(rng.standard_normal(m),[3000,11000],'band')*np.sin(np.pi*t/.5)**2,'sift.mp3',.4)
road();mill();fx()
