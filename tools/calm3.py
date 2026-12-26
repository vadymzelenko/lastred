# ставит спокойную светотень во все рендереры: пятна вместо точек
import re,sys
FN=r'''
static int HM=-1;static unsigned char CO[65536];
static void calm(int W,int H,int ST,const float*val,const int*idm,const int*idz,unsigned char*out,int sky,float lo,float hi){
 static float s[65536];static unsigned char o[65536];if(HM<0)HM=getenv("HM")?atoi(getenv("HM")):0;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*ST+x;float a=0,w=0;for(int v=-1;v<=1;v++)for(int u=-1;u<=1;u++){int X=x+u,Y=y+v;if(X<0||Y<0||X>=W||Y>=H)continue;int j=Y*ST+X;if(idm[j]!=idm[i])continue;float k=(u||v)?.45f:2.2f;if(fabsf(val[j]-val[i])>.42f)k*=.15f;a+=k*val[j];w+=k;}s[i]=a/w;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*ST+x;float z=(s[i]-lo)/(hi-lo);int c;
  CO[i]=2;if(HM==0)c=z>.47f;else if(HM==2){static const int B2[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};float q=(z-.46f)*4.5f+.5f;c=q>(B2[(y&3)*4+(x&3)]+.5f)/16;CO[i]=q>.95f?1:q<.05f?0:2;}else{c=z>.52f?1:z<.34f?0:-1;if(c<0){int d=(x+y)&3;c=d==0;}}
  o[i]=c;}
 // соринки меньше трёх точек
 if(HM==0)for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*ST+x,n=0,t=0;for(int v=-1;v<=1;v++)for(int u=-1;u<=1;u++){int X=x+u,Y=y+v;if((!u&&!v)||X<0||Y<0||X>=W||Y>=H)continue;t++;n+=o[Y*ST+X]==o[i];}if(n<=1&&t==8)o[i]^=1;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*ST+x;if(sky&&idm[i]==0)continue;out[i]=o[i];}
 if(HM!=2)memcpy(CO,o,sizeof CO);
}
'''
def patch(src,dst):
    s=open(src).read();n=0
    # тон
    def rep(m):
        nonlocal n;n+=1;l=m.group(0)
        N='N' if '<N' in l else None;W,H,ST=('N','N','N') if N else ('W','H','256')
        sky=1 if 'idm[y][x]!=SKY' in l else 0
        lo,hi=('S>=200?.34f:.16f','S>=200?.62f:.84f') if sky else ('.13f','.80f')
        return f' calm({W},{H},{ST},&val[0][0],&idm[0][0],0,&out[0][0],{sky},{lo},{hi});static unsigned char o0[{ST}][{ST}];memcpy(o0,CO,sizeof o0);'
    s=re.sub(r'^ *for\(int y=0;y<[NH];y\+\+\)for\(int x=0;x<[NW];x\+\+\)[^\n]*B\[\(y&3\)\*4\+\(x&3\)\][^\n]*$',rep,s,flags=re.M)
    s,k1=re.subn(r'val\[y\]\[x\]>\.62f&&val\[Y\]\[X\]>\.62f','o0[y][x]==1&&o0[Y][X]==1',s)
    s,k2=re.subn(r'else if\(m<\.1[34]f','else if(m<(HM==0?.30f:.14f)&&(HM==2||!o0[y][x]&&!o0[Y][X])',s)
    i=s.index('int main(');s=s[:i]+FN+s[i:]
    if '#include <string.h>' not in s:s='#include <string.h>\n#include <stdlib.h>\n'+s
    print(src,n,k1,k2);open(dst,'w').write(s)
for a,b in(('k_d.c','q3/k.c'),('v/s.c','q3/s.c'),('v/s2.c','q3/s2.c'),('v/s3.c','q3/s3.c'),('v/m.c','q3/m.c'),('v/m3.c','q3/m3.c')):patch(a,b)
