from mus import *
def m5(): # Подзолье: тихая лютня, 3/4, спокойно
    M=Mix(92); b=.62; bar=3*b
    H=[['D3','A3','F4'],['C3','G3','E4'],['Bb2','F3','D4'],['F2','C4','A3'],['G2','D3','Bb3'],['D3','A3','F4'],['C3','G3','E4'],['D3','A3','D4']]
    mel=[[('A4',2),('G4',1),('E4',3),('F4',1),('G4',1),('F4',1),('C4',3),('D4',2),('G4',1),('F4',3),('E4',2),('C4',1),('D4',3)],
         [('D5',2),('C5',1),('G4',2),('A4',1),('Bb4',2),('A4',1),('F4',3),('G4',1),('A4',1),('Bb4',1),('A4',3),('G4',1),('F4',1),('E4',1),('D4',3)]]
    for k in range(6):
        for i,c in enumerate(H):
            s=.2+(k*8+i)*bar
            if s>86:break
            for j,o in enumerate((0,1,2) if k%3!=1 else (0,.5,1,1.5,2)): M.add(pluck(c[(0,1,2,1,2)[j]],3.2,.35),s+o*b+rng.uniform(0,.012),.5 if j==0 else .34,-.3,.4)
            if k>=1:
                for j,n in enumerate(c): M.add(pad(n,bar*.96,1,1.6,800),s,.17,-.3+.3*j,.6)
        if k in(1,3): melody(M,mel[k//2],.2+k*8*bar,b,lambda f,L:pluck(f,3.4,.55),.55,.3,.55)
        if k==4: melody(M,mel[0],.2+k*8*bar,b,lambda f,L:pad(f/1,L*.95,.25,.9,1500,.004),.36,.3,.7)
        if k==2:
            for i,n in ((0,'A5'),(4,'F5'),(7,'D5')): M.add(bell(n,5),.2+(16+i)*bar,.22,.4,.9)
    M.save('music/5-podzole.mp3',fin=.05,fout=4,peak=.7,rt=2.6)
def m6(): # погреб
    M=Mix(60)
    for n,g in(('D1',.8),('Eb2',.16),('A1',.35)): M.add(pad(n,56,5,3,420),0,g,0,.5)
    for i in range(14): M.add(piano(['D3','A3','G#3','F3','Bb3'][i*3%5],6,.7),4+i*3.9+rng.uniform(0,.8),.38,rng.uniform(-.6,.6),1)
    for i in range(9):
        m=int(.4*SR); t=np.arange(m)/SR; M.add(np.sin(2*np.pi*np.cumsum(700+rng.uniform(-200,300)+2200*t)/SR)*np.exp(-t*26),3+i*6.3+rng.uniform(0,2),.12,rng.uniform(-.8,.8),1.4)
    M.save('music/6-pogreb.mp3',fin=1.5,fout=4,peak=.6,rt=5)
m5();m6()
