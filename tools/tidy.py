# убирает одиночные точки и зубчики по краю у рыцаря
import numpy as np,glob,cv2
from PIL import Image
def tidy(b):
    b=b.copy()
    for _ in range(3):
        n=cv2.boxFilter(b.astype(np.float32),-1,(3,3),normalize=False,borderType=cv2.BORDER_REFLECT)-b
        P=np.pad(b,1,mode='edge');s=P[:-2,1:-1]+P[2:,1:-1]+P[1:-1,:-2]+P[1:-1,2:]
        b=np.where((b==1)&((n<=1)|((s==1)&(n<=3))|(s==0)&(n<=2)),0,np.where((b==0)&((n>=7)|((s==3)&(n>=5))|(s==4)&(n>=6)),1,b)).astype(np.uint8)
    return b
if __name__=='__main__':
    F=sorted(glob.glob('/home/claude/k/q/o/13_*.raw'));a=None
    for f in F:
        b=np.fromfile(f,np.uint8).reshape(128,128);c=tidy(b);c.tofile(f)
        if f.endswith('_140.raw'):a=(b,c)
    S=Image.new('L',(1040,520),120)
    for i,x in enumerate(a):S.paste(Image.fromarray((x*210+40).astype(np.uint8)).resize((512,512),0),(i*520,0))
    S.save('/home/claude/k/ui.png')
