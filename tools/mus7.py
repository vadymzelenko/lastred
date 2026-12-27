from mus import *
C=[('D2','A2','F#3'),('G2','D3','B3'),('A2','E3','C#4'),('D2','A2','F#3'),('B1','F#2','D3'),('G2','D3','B3'),('A1','E2','C#3'),('D2','A2','F#3')]
A=[('D4',2),('F#4',1),('A4',2),('G4',1),('F#4',1),('E4',1),('F#4',1),('D4',3),('F#4',2),('A4',1),('D5',2),('B4',1),('A4',3),('A4',3)]
B=[('B4',2),('D5',1),('E5',2),('D5',1),('C#5',1),('B4',1),('A4',1),('F#4',3),('G4',2),('B4',1),('A4',2),('E4',1),('F#4',3),('D4',3)]
def tsveta(): # цвета приходят по одному: струна, голос, флейта, весь оркестр
    b=.58;bar=3*b;n=80;M=Mix(n*bar)
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        for j,m in enumerate((c[0],c[1],c[2],c[1],c[2],c[1])):M.add(pluck(m,2.4,.3),s+j*b/2,.17 if j else .26,-.3+.1*j,.6)
        if k>1:
            for q,m in enumerate(c):M.add(pad(m,bar*.95,.8,1.4,560+60*k),s,.09+.012*k,-.4+.4*q,.7)
        if k>4:M.add(drum(70,.6,.10),s,.10,0,.8);M.add(drum(110,.3,.2),s+2*b,.05,.3,.6)
    P=lambda f,L:pluck(f,min(4,L+1),.4);V=lambda f,L:voice(f,L,.4,1.4);F=lambda f,L:bell(f*2,min(5,L+2));S=lambda f,L:pad(f*1.0,L,.35,1.0,1500)
    for k,(T,I,g,p) in enumerate([(A,P,.26,.1),(B,P,.26,.1),(A,V,.24,-.1),(B,V,.22,-.1),(A,F,.12,.3),(B,F,.12,.3),(A,S,.34,0),(B,S,.34,0),(A,V,.24,.1),(B,P,.28,0)]):
        melody(M,T,k*8*bar,b,I,g,p,1.1)
        if k>5:melody(M,T,k*8*bar,b,lambda f,L:piano(f,min(5,L+2),.35),.20,-.2,1)
    M.save('music/18-tsveta.mp3',fin=.02,fout=.1,peak=.7,rt=3.8)
def velmar(): # Вельмар снова цветной: первая тема игры в мажоре, все вместе
    b=.46;bar=3*b;n=48;M=Mix(n*bar)
    for i in range(n):
        s=i*bar;c=C[i%8];k=i//8
        M.add(pluck(c[0],3,.4),s,.34,-.2,.4)
        for j in(1,2):M.add(pluck(c[1],1.6,.4),s+j*b,.16,.25,.4);M.add(pluck(c[2],1.6,.4),s+j*b,.15,.1,.4)
        for q,m in enumerate(c):M.add(pad(m,bar*.95,.4,1,1000),s,.15,-.4+.4*q,.6)
        M.add(drum(80,.5,.2),s,.16,0,.5);M.add(drum(150,.25,.5),s+b,.07,.3,.5);M.add(drum(150,.25,.5),s+2*b,.07,.3,.5)
        if i%4==0:M.add(bell('D5',5),s,.10,.4,1.2)
    for k in range(6):
        T=B if k%2 else A
        melody(M,T,k*8*bar,b,lambda f,L:pad(f,L,.15,.7,2200),.40,.1,.9)
        melody(M,T,k*8*bar,b,lambda f,L:pluck(f*2,min(3,L+1),.5),.16,-.3,.8)
        if k>1:melody(M,T,k*8*bar,b,lambda f,L:voice(f,L,.2,1),.20,0,1.2)
    M.save('music/19-velmar.mp3',fin=.02,fout=.1,peak=.75,rt=3.2)
tsveta();velmar()
