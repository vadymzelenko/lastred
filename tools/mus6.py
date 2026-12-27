from mus import *
def pole(): # поле: ветер, редкие ноты рояля, далёкий низкий хор
    M=Mix(96);M.add(noise(100,140,620,.07)*.10,0,1,-.2,.4);M.add(noise(100,900,2400,.045)*.022,0,1,.4,.6)
    for i,c in enumerate([('D2','A2'),('Bb1','F2'),('G1','D2'),('D2','A2'),('F2','C3'),('G1','D2'),('A1','E2'),('A1','E2')]):
        for j,n in enumerate(c):M.add(pad(n,10,3.4,4,340),i*12,.26,-.3+.6*j,.8)
    for n,t in(('D5',5),('A4',8.5),('F4',13),('E4',26),('F4',29),('A4',33),('D5',47),('C5',50.5),('A4',55),('G4',69),('F4',72),('E4',75.5),('D4',82)):M.add(piano(n,7,.25),t,.24,.15,1.6)
    for t in(20,62):M.add(voice('D4',8,3,4),t,.09,-.4,1.8)
    M.save('music/16-pole.mp3',fin=2,fout=4,peak=.5,rt=5.5)
def tishina(): # тихое место: тема впервые звучит в мажоре
    b=.86;bar=3*b;n=32;M=Mix(n*bar)
    C=[('D2','A2','F#3'),('G2','D3','B3'),('A2','E3','C#4'),('D2','A2','F#3'),('B1','F#2','D3'),('G2','D3','B3'),('A1','E2','C#3'),('D2','A2','F#3')]
    A=[('D4',2),('F#4',1),('A4',2),('G4',1),('F#4',1),('E4',1),('F#4',1),('D4',3),('F#4',2),('A4',1),('D5',2),('B4',1),('A4',3),('A4',3)]
    B=[('B4',2),('D5',1),('E5',2),('D5',1),('C#5',1),('B4',1),('A4',1),('F#4',3),('G4',2),('B4',1),('A4',2),('E4',1),('F#4',3),('D4',3)]
    for i in range(n):
        s=i*bar;c=C[i%8];M.add(piano(c[0],5,.28),s,.32,-.1,.6)
        for j in(1,2):M.add(piano(c[j],4,.22),s+j*b,.18,.2,.7)
        for q,m in enumerate(c):M.add(pad(m,bar*.95,1.1,1.8,620 if i<16 else 860),s,.10+.04*(i>15),-.4+.4*q,.8)
    melody(M,A,0,b,lambda f,L:piano(f,min(6,L+2),.3),.26,.1,1.2);melody(M,B,8*bar,b,lambda f,L:pluck(f,min(4,L+1),.35),.24,-.2,1)
    melody(M,A,16*bar,b,lambda f,L:voice(f,L,.5,1.6),.24,.1,1.4);melody(M,B,24*bar,b,lambda f,L:voice(f,L,.5,1.6),.22,-.1,1.4)
    for i in(16,20,24,28):M.add(bell('D5',5),i*bar,.10,.4,1.4)
    M.save('music/17-tishina.mp3',fin=.02,fout=.05,peak=.62,rt=4.8)
pole();tishina()
