from PIL import Image
import sys
H=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
N=['C0','SKY','WAT','GRS','LEF','ROF','SKN','HAIR','WOD','STN','GLD','STL','YEL','BLU','GRN','ORG','VIO','DRK','LIT','SNW','BRD','RED','HSE','DRM','NGT','TEA','PNK']
OK=dict(C0='#fafafa #282623',SKY='#a9dcf2 #2f6690',WAT='#5fb0de #245a86',GRS='#a8d36b #3f7a3a',LEF='#6cb84c #22542f',ROF='#ee8d4a #8a3d22',SKN='#f8d5b0 #a5643f',HAIR='#b07a48 #54331f',WOD='#c99a63 #5e3d25',STN='#e6d8be #7a6a55',GLD='#f6cf4e #946414',STL='#dfe7ee #4f5d6e',YEL='#f7ce46 #a06c12',BLU='#6fa8e6 #274a86',GRN='#8cc764 #2f6136',ORG='#f29a4e #94451d',VIO='#b592dc #533378',DRK='#a08a78 #453a3a',LIT='#ffe27a #2c3350',SNW='#ffffff #6f8fb0',BRD='#f1ece2 #7d776e',RED='#d62428 #8a1218',HSE='#f7ead0 #8d7355',DRM='#f3dfb8 #7a5a38',NGT='#fdf3c0 #1f3059',TEA='#6cc4b8 #1f5a58',PNK='#f3a6bd #94405f')
BAD=dict(C0='#fafafa #282623',SKY='#b8e27a #5a7a1e',WAT='#f2a04e #8a3d16',GRS='#f08fb0 #8a2c52',LEF='#b48ae0 #4d2c78',ROF='#7fd0c8 #1f5f63',SKN='#93b8ea #2f4f8a',HAIR='#8fd46a #2f6a2f',WOD='#e59ad0 #6e2c62',STN='#f5d860 #8a6a12',GLD='#9adbb0 #2b6a4a',STL='#f2b07a #7a3f1c',YEL='#8a9be8 #323f8c',BLU='#f29a4e #8c3f18',GRN='#e79ac0 #7a2c55',ORG='#7cc8e8 #245a80',VIO='#d8e06a #6a7018',DRK='#7fb8a0 #2a5848',LIT='#a8f0a0 #4a2250',SNW='#fbe6f2 #9a6a9a',BRD='#a8e0c8 #3a7a62',RED='#d62428 #8a1218',HSE='#c8b0f0 #5a3f90',DRM='#a8d8f0 #3a6a8a',NGT='#d8ffb0 #5a1f3a',TEA='#f0906a #8a3018',PNK='#9ad86a #356a20')
def col(b,P):
    T=[tuple(map(H,P[n].split())) for n in N];im=Image.new('RGB',(128,128));D=[]
    for v in b:
        o,c=v&3,v>>2;D.append((214,36,40) if o==2 else (T[c][0] if o else T[c][1]) if P else None)
    im.putdata(D);return im
def outl(b,P): # контур остаётся чернильным
    im=col(b,P);px=im.load()
    return im
if __name__=='__main__':
    F=sys.argv[2:];S=Image.new('RGB',(5*264,((len(F)+4)//5)*264),(90,90,200))
    for i,f in enumerate(F):S.paste(col(open('f/'+f,'rb').read(),BAD if sys.argv[1]=='bad' else OK).resize((256,256),0),(i%5*264,i//5*264))
    S.save('../ui.png')
