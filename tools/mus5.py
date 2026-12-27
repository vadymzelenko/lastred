from mus import *
def stol(): # столица: сломанная шкатулка играет вальс для пустых стульев
    b=.60;bar=3*b;n=48;M=Mix(n*bar)
    C=[('D2','A3','F3'),('D2','A3','F3'),('G2','Bb3','D3'),('G2','Bb3','D3'),('A2','G3','C#3'),('A2','G3','E3'),('D2','A3','F3'),('A1','E3','C#3')]
    W=[('D5',2),('F5',1),('A5',3),('G5',2),('Bb5',1),('A5',3),('G5',1),('F5',1),('E5',1),('C#5',3),('D5',3),('D5',3)]
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        if k!=3:
            M.add(pluck(c[0],3,.25),s,.30,-.2,.6)
            for j in(1,2):M.add(pluck(c[1],1.6,.3),s+j*b,.11,.25,.6);M.add(pluck(c[2],1.6,.3),s+j*b,.10,-.25,.6)
        for j in range(3):
            m=int(.05*SR);t=np.arange(m)/SR;M.add(np.sin(2*np.pi*(1700 if j else 2100)*t)*np.exp(-t*110),s+j*b,.05,.5,.5)
        if k>1:
            for q,m in enumerate(c):M.add(pad(m,bar*.95,.9,1.4,560),s,.09,-.4+.4*q,.7)
    for r in(0,2,4,5):
        t=r*8*bar
        for j,(m,L) in enumerate(W):
            skip=(r==4 and j in(3,4,8))
            if not skip:M.add(bell(hz(m)*(1.0 if j%5 else .994),3.5),t,.15,-.3,1.2)
            t+=L*b
    M.save('music/13-stolitsa.mp3',fin=.02,fout=.05,peak=.6,rt=3.6)
def dvor(): # дворец: шаги, низкие струны, хор за стеной
    M=Mix(90);C=[('D2','A2','E3'),('Bb1','F2','D3'),('G1','D2','A2'),('A1','E2','Bb2'),('D2','A2','F3'),('F2','C3','G3'),('G1','D2','Bb2'),('A1','E2','C#3')]
    for i,c in enumerate(C):
        s=i*11
        for j,n in enumerate(c):M.add(pad(n,10,2.8,3,430),s,.36,-.3+.3*j,.7)
        if i%2:M.add(voice(hz(c[2])*2,7,2.4,3),s+2,.15,.4,1.5)
        for k in range(4):
            M.add(drum(58,.5,.12),s+1+k*2.6,.14,-.5+.1*k,1.4);M.add(drum(54,.5,.10),s+1.5+k*2.6,.10,-.3+.1*k,1.4)
    for n,t,L in(('A4',6,3),('F4',9.5,3),('E4',28,4),('D4',33,3),('A4',50,3),('C5',53.5,2),('Bb4',56,4),('A4',72,5)):M.add(piano(n,L+2,.3),t,.26,.1,1.2)
    M.add(noise(90,120,500,.05)*.05,0,1,0,.3);M.save('music/14-dvorets.mp3',fin=1.5,fout=4,peak=.6,rt=5)
def ilva(): # королева: тема целиком, медленно, голос и рояль
    b=.80;bar=3*b;n=32;M=Mix(n*bar)
    C=[('D2','A2','F3'),('F2','C3','A3'),('G2','D3','B3'),('D2','A2','F3'),('Bb1','F2','D3'),('F2','C3','A3'),('G1','D2','Bb2'),('A1','E2','C#3')]
    for i in range(n):
        s=i*bar;c=C[i%8];M.add(piano(c[0],5,.3),s,.36,-.1,.5)
        for j in(1,2):M.add(piano(c[j],4,.25),s+j*b,.20,.2,.6)
        for q,m in enumerate(c):M.add(pad(m,bar*.95,1,1.6,640),s,.12,-.4+.4*q,.7)
    melody(M,TH,8*bar,b,lambda f,L:voice(f*1,L,.5,1.6),.26,.1,1.3);melody(M,TH2,16*bar,b,lambda f,L:voice(f,L,.5,1.6),.26,-.1,1.3)
    melody(M,TH,24*bar,b,lambda f,L:piano(f*2,min(6,L+2),.35),.30,.2,1);melody(M,TH,0,b,lambda f,L:pluck(f,min(4,L+1),.35),.20,-.3,.9)
    M.save('music/15-ilva.mp3',fin=.02,fout=.05,peak=.62,rt=4.4)
stol();dvor();ilva()
