from mus import *
def les(): # белый лес: хрусталь, воздух, далёкое сердце барабана
    M=Mix(96);C=[('D3','A3','E4'),('Bb2','F3','D4'),('G2','D3','A3'),('A2','E3','B3'),('D3','A3','F4'),('F2','C3','G3'),('G2','D3','Bb3'),('A2','E3','A3')]
    for i,c in enumerate(C):
        s=i*11.5
        for j,n in enumerate(c):M.add(pad(n,10.5,3,3,520),s,.26,-.4+.4*j,.9)
        for k in range(5):
            t=s+k*2.1+rng.uniform(0,.5);M.add(bell(hz(c[(k*2+i)%3])*(4 if k&1 else 2),4),t,.085,rng.uniform(-.8,.8),1.7)
    mel=[('A4',4,3),('D5',7.4,2),('C5',9.6,2),('A4',16,4),('F4',21,2),('G4',27,3),('E4',30.4,3),('D5',46,3),('E5',49.4,2),('D5',51.6,2),('A4',58,4),('Bb4',69,3),('A4',72.4,2),('G4',74.6,2.4),('A4',81,5)]
    for n,t,L in mel:M.add(voice(n,L,1,2.4),t,.17,.2,1.5);M.add(pluck(hz(n),3.5,.3),t,.13,-.3,1)
    for i in range(16):M.add(drum(70,.8,.05),i*6+1.0,.20,.3,1.2);M.add(drum(66,.7,.04),i*6+1.42,.13,.3,1.2)
    M.add(noise(96,900,3800,.05)*.02,0,1,0,.4);M.save('music/11-les.mp3',fin=1.5,fout=4,peak=.58,rt=5)
def mirk(): # колыбельная с барабаном, 3/4
    b=.62;bar=3*b;n=48;M=Mix(n*bar)
    C=[('D2','A2','D3','F3'),('F2','C3','F3','A3'),('G2','D3','G3','B3'),('D2','A2','D3','F3'),('Bb1','F2','D3','F3'),('F2','C3','F3','A3'),('G1','D2','G2','Bb2'),('A1','E2','A2','C#3')]
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        M.add(pluck(c[0],3,.3),s,.36,-.1,.4)
        for j,o in enumerate((1,2)):M.add(pluck(c[2+j],2.4,.35),s+o*b,.20,.3,.5)
        if k:
            for q,m in enumerate(c[1:]):M.add(pad(m,bar*.95,.8,1.4,620),s,.11,-.4+.4*q,.6)
        if k in(1,2,4,5):
            for t,g in((0,.16),(b,.08),(2*b,.09),(2.5*b,.06)):M.add(drum(150,.22,.7),s+t,g,.35,.6)
    M.add(np.zeros(10),0)
    for r in(1,3):melody(M,TH,r*8*bar,b,lambda f,L:piano(f,min(6,L+2),.4),.42,-.2,.7)
    for r in(2,4):melody(M,TH2,r*8*bar,b,lambda f,L:piano(f*2,min(5,L+2),.3),.28,.25,.9)
    melody(M,TH,4*8*bar,b,lambda f,L:bell(f*2,L+2),.10,.5,1.3)
    M.save('music/12-mirk.mp3',fin=.02,fout=.05,peak=.62,rt=3.6)
les();mirk()
