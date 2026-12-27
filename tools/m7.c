#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float f;typedef struct{f x,y,z;}V;
#define N 128
#ifndef SS
#define SS 3
#endif
static inline V v(f a,f b,f c){V r={a,b,c};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,f s){return v(a.x*s,a.y*s,a.z*s);}
static inline f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline f len(V a){return sqrtf(dot(a,a));}
static inline V nrm(V a){return mul(a,1/len(a));}
static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;}
static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline f mix(f a,f b,f t){return a+(b-a)*t;}
static inline f smin(f a,f b,f k){f h=cl(.5f+.5f*(b-a)/k,0,1);return mix(b,a,h)-k*h*(1-h);}
static inline V ry(V p,f a){f c=cosf(a),s=sinf(a);return v(c*p.x-s*p.z,p.y,s*p.x+c*p.z);}
static inline V rz(V p,f a){f c=cosf(a),s=sinf(a);return v(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
static inline V rx(V p,f a){f c=cosf(a),s=sinf(a);return v(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
static f h2(int x,int y){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static f ns(f x,f y){int i=floorf(x),j=floorf(y);f a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mix(mix(h2(i,j),h2(i+1,j),a),mix(h2(i,j+1),h2(i+1,j+1),a),b);}
static f fbm(f x,f y){return ns(x,y)*.5f+ns(x*2,y*2)*.3f+ns(x*4,y*4)*.2f;}
static f ell(V p,V r){f k0=len(v(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(v(p.x/r.x/r.x,p.y/r.y/r.y,p.z/r.z/r.z));return k1<1e-5?-.2f:k0*(k0-1)/k1;}
static f box(V p,V b,f r){V q=v(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(v(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0)))+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static f cap(V p,V a,V b,f r0,f r1){V pa=sub(p,a),ba=sub(b,a);f h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mix(r0,r1,h);}
static f cylY(V p,f r,f h){f a=hypotf(p.x,p.z)-r,b=fabsf(p.y)-h;return fminf(fmaxf(a,b),0)+hypotf(fmaxf(a,0),fmaxf(b,0));}
static int S;static int NOS=0;static f T;static int ID;
enum{SKY,METAL,DARK,CLOTH,MAIL,SKIN,BEARD,STONE,SNOW,RED,STEM,WOOD,EYE,FIG,HOLE,PAT,FACE,LIT,HAIR,HOUSE,PLATE,GROUND,SKYL};
static f PP,GU,GV;static int GK;
#define U(D,I) {f _d=(D);if(_d<d){d=_d;id=I;}}
/* ---- рыцарь ---- */
static f helm(V p,int*id){ // центр головы, лицом к +z
 f y=p.y,a=atan2f(p.x,p.z);
 f r=y<-.15f?mix(.60f,.69f,ss(-1.0f,-.15f,y)):.69f*sqrtf(fmaxf(.0f,1-powf(cl((y+.15f)/1.28f,0,1),2.6f)));
 f ridge=expf(-a*a*26)*.10f*ss(1.0f,.2f,y);
 f vert=ss(.16f,.10f,fabsf(p.x))*(p.z>0)*.045f*(y<.9f);
 f brow=ss(.10f,.065f,fabsf(y-.30f))*.045f, low=ss(.10f,.07f,fabsf(y+.88f))*.045f;
 f band=fmaxf(vert,fmaxf(brow,low));
 f rv=0;{f k=a*7;f q=k-roundf(k);f dx=q/7*.7f;rv=fmaxf(rv,ss(.045f,.02f,hypotf(dx,y-.30f))*.035f);rv=fmaxf(rv,ss(.045f,.02f,hypotf(dx,y+.88f))*.035f);}
 f R=r+ridge+band+rv;
 f d=(hypotf(p.x*1.06f,p.z*.93f)-R)*.62f;
 d=fmaxf(fmaxf(d,-y-1.0f),y-1.135f);
 *id=METAL;
 f slit=box(sub(p,v(0,.13f+fabsf(p.x)*-.05f,.8f)),v(.66f,.055f,.6f),.01f);slit=fmaxf(slit,.075f-fabsf(p.x));
 f s2=box(sub(p,v(0,-.35f,.9f)),v(.026f,.36f,.5f),.01f);s2=1;
 for(int i=0;i<3;i++)for(int j=0;j<4;j++){f x=.22f+i*.13f;s2=fminf(s2,hypotf(fabsf(p.x)-x,y+.18f+j*.14f+i*.03f)-.033f);}
 if(p.z<0)s2=1;
 f crack=fabsf(p.x+.33f+.07f*sinf(y*19)+.05f*sinf(y*41+1))-.016f*ss(.95f,.35f,y);crack=fmaxf(crack,fmaxf(.38f-y,-p.z));
 f c=fminf(slit,fminf(s2,crack));
 if(-c>d-.0f){d=fmaxf(d,-c);*id=HOLE;}
 f in=(hypotf(p.x*1.06f,p.z*.93f)-R+.10f)*.62f; if(in<d&&*id==HOLE){d=fmaxf(in,-y-1);*id=HOLE;}
 return d;
}
static f YAW=-.62f;static f knight(V p,int*o){
 f d=1e9;int id=0,h;f br=.012f*sinf(T);
 V q=sub(p,v(0,1.0f+br,0));q=ry(q,YAW);q=rx(q,-.06f);f hd=helm(q,&h);U(hd,h);
 V b=ry(p,-.28f);b.y-=br*.6f;
 // бармица
 {f y=b.y;f r=mix(1.02f,.55f,ss(-.75f,.10f,y));f c=(hypotf(b.x*.92f,b.z)-r)*.6f;c=fmaxf(c,fmaxf(y-.2f,-y-.62f-.05f*cosf(atan2f(b.x,b.z)*9)));U(c,MAIL);}
 // кираса
 {V c=sub(b,v(0,-1.35f,.05f));f e=ell(c,v(.98f,1.05f,.78f));e-=.05f*expf(-c.x*c.x*90)*(c.z>0);e-=.03f*ss(.05f,.03f,fabsf(c.y+.1f+.25f*c.x*c.x));U(e*.8f,METAL);}
 // наплечники
 for(int s=-1;s<=1;s+=2){V c=sub(b,v(s*1.16f,-.78f,.02f));c.x*=s;c=rz(c,.42f);
  for(int i=0;i<4;i++){V e=add(c,v(-.10f*i,.23f*i,0));f r=.60f-.035f*i;f k=ell(e,v(r,.44f,r*1.02f));k=fmaxf(k,-(e.y+.07f));k-=.012f+.022f*ss(.07f,.0f,e.y+.06f);U(k*.8f,METAL);}
  V a=add(c,v(-.36f,1.0f,0));U(cap(a,v(0,.3f,0),v(.12f,-1.4f,.1f),.36f,.30f),DARK);
 }
 // плащ за спиной
 {V c=sub(b,v(0,-1.3f,-.62f));f a=atan2f(c.x,c.z);f fo=.06f*sinf(a*17+c.y*1.5f)+.03f*sinf(a*31);f r=1.45f-.42f*ss(-1.4f,1.1f,c.y);f k=(hypotf(c.x*.86f,c.z*1.7f)-r-fo)*.45f;k=fmaxf(k,c.y-.93f-.05f*sinf(a*6));k=fmaxf(k,c.z-.25f);U(k,CLOTH);}
 // меч за спиной
 {V c=sub(p,v(1.28f,.55f,-.75f));c=rz(c,-.40f);f w=.15f;f bl=box(sub(c,v(0,-1.2f,0)),v(w,1.75f,.05f),.0f);bl=fmaxf(bl,(fabsf(c.x)*.9f+fabsf(c.z)*3-w)*.4f);U(bl,METAL);
  U(box(sub(c,v(0,.62f,0)),v(.52f,.06f,.07f),.03f),METAL);U(cylY(sub(c,v(0,.95f,0)),.055f+.012f*sinf(c.y*50),.3f)*.8f,DARK);U(len(sub(c,v(0,1.34f,0)))-.125f,METAL);
  for(int s=-1;s<=1;s+=2)U(len(sub(c,v(s*.54f,.62f,0)))-.09f,METAL);}
 *o=id;return d;
}
/* ---- дед Сыч ---- */
static f owl(V p,int*o){
 f d=1e9;int id=0;f nod=.03f*sinf(T);
 V h=sub(p,v(0,.95f,0));h=rz(h,.10f);h=rx(h,.10f+nod);h=ry(h,-.25f);
 // капюшон
 {V c=sub(h,v(0,.12f,-.18f));f a=atan2f(c.x,c.y);f o1=ell(c,v(.98f,1.12f+.0f,1.0f))-.035f*sinf(c.z*11+a*2)*ss(.4f,.0f,c.z);f in=ell(sub(c,v(0,-.12f,.22f)),v(.80f,.94f,1.2f));f k=fmaxf(o1*.7f,-in);k=fmaxf(k,c.z-.62f-.1f*c.y);
  V t=sub(h,v(0,1.05f,-.45f));k=smin(k,cap(t,v(0,0,0),v(.18f,.45f,-.5f),.34f,.08f),.3f);U(k*.8f,CLOTH);}
 // лицо
 {f f0=ell(sub(h,v(0,.05f,.0f)),v(.60f,.78f,.62f));
  f0=smin(f0,cap(h,v(0,.22f,.56f),v(.02f,-.16f,.92f),.075f,.15f),.09f);
  f0=smin(f0,len(sub(h,v(0,-.20f,.86f)))-.13f,.05f);
  for(int s=-1;s<=1;s+=2){f0=smin(f0,len(sub(h,v(s*.12f,-.18f,.76f)))-.085f,.04f);f0=smin(f0,ell(sub(h,v(s*.37f,-.16f,.42f)),v(.15f,.13f,.13f)),.08f);
   f e=len(sub(h,v(s*.25f,.17f,.64f)))-.215f;f0=-smin(-f0,e,.05f);}
  f0-=.022f*sinf(h.y*30+2*fabsf(h.x))*ss(.46f,.52f,h.y);
  f0+=.02f*ss(.03f,.0f,fabsf(fabsf(h.x)-.20f-(-.18f-h.y)*.7f))*(h.y<-.15f&&h.y>-.5f);
  U(f0*.7f,SKIN);
  // глаза: один широко открыт, другой прищурен
  U(len(sub(h,v(-.25f,.17f,.48f)))-.195f,EYE);U(len(sub(h,v(.25f,.17f,.46f)))-.175f,EYE);
  {V e=sub(h,v(.25f,.17f,.47f));f l=len(e)-.200f;l=fmaxf(l,-(fabsf(e.y+.02f)-.022f));U(l,SKIN);}
  for(int s=-1;s<=1;s+=2){V e=sub(h,v(s*.28f,s<0?.43f:.37f,.58f));e.x*=s;e=rz(e,s<0?-.38f:.15f);f k=ell(e,v(.26f,.065f,.11f));k-=.025f*sinf(e.x*34+e.y*18);U(k*.6f,BEARD);}
 }
 // борода и усы
 {V c=sub(h,v(0,-.95f,.36f));f w=mix(.10f,.72f,ss(-1.25f,.35f,c.y));f k=(hypotf(c.x,c.z*1.35f)-w-.07f*sinf(c.x*19+4*sinf(c.y*2.6f+c.x*2)))*.45f;k=fmaxf(k,c.y-.56f+.7f*c.x*c.x*0);k=fmaxf(k,-c.y-1.3f);
  V m=sub(h,v(0,-.33f,.66f));f mo=ell(m,v(.17f,.05f,.2f));k=fmaxf(k,-mo);U(k,BEARD);
  for(int s=-1;s<=1;s+=2){V a=h;a.x*=s;f u=cap(a,v(.05f,-.32f,.78f),v(.42f,-.62f,.62f),.10f,.03f)-.018f*sinf(a.x*40-a.y*50);U(u*.6f,BEARD);}}
 // плечи
 {V c=sub(p,v(0,-1.35f,-.25f));f a=atan2f(c.x,c.z);f k=ell(c,v(1.55f,1.5f,.95f))-.05f*sinf(a*15+c.y*2)-.03f*sinf(a*27-c.y*3);U(k*.6f,CLOTH);}
 // руки и чаша
 {V c=sub(p,v(0,-1.02f,1.18f));f bo=len(v(c.x,c.y,c.z))-.46f;bo=fmaxf(bo,c.y-.06f);bo=fmaxf(bo,-(len(c)-.40f));bo-=.012f;U(bo,WOOD);U(fmaxf(len(c)-.41f,c.y+.05f),DARK);
  for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){V a=c;a.x*=s;f y=-.04f-i*.105f;f z=.30f-.02f*i;f q=cap(a,v(.50f-i*.05f,y-.05f,.02f),v(.30f-i*.035f,y,z+.06f),.062f,.058f);q=fminf(q,cap(a,v(.30f-i*.035f,y,z+.06f),v(.13f,y+.01f,z+.13f-i*.02f),.056f,.045f));U(q,SKIN);
   U(cap(a,v(.52f,-.2f,-.02f),v(1.05f,-.55f,-.45f),.20f,.40f)-.02f*sinf(a.x*24+a.y*12),CLOTH);}}
 *o=id;return d;
}
/* ---- цветок ---- */
static f flower(V p,int*o){
 f d=1e9;int id=0;f sw=.05f*sinf(T);
 f g=p.y+1.25f-.30f*fbm(p.x*.55f+3,p.z*.55f)-.05f*fbm(p.x*3,p.z*3)-.28f*expf(-((p.x-.3f)*(p.x-.3f)+(p.z+.2f)*(p.z+.2f))*.7f);U(g*.7f,SNOW);
 // барабан
 {V c=sub(p,v(.35f,-.62f,-.1f));c=rz(c,.42f);c=rx(c,-.62f);f a=atan2f(c.x,c.z),r=hypotf(c.x,c.z);
  f k=cylY(c,.74f,.46f);f rope=0;{f u=a*8/6.2832f;u=u-floorf(u);f tr=fabsf(u-.5f)*2;rope=ss(.10f,.05f,fabsf((c.y/.40f*.5f+.5f)-tr)*.6f)*.03f*(fabsf(c.y)<.4f);}
  k-=rope;for(int s=-1;s<=1;s+=2)k=fminf(k,cylY(sub(c,v(0,s*.44f,0)),.80f,.075f)-.012f);
  f hole=hypotf(c.x+.05f+.05f*sinf(a*7),c.z+.02f)-.34f-.10f*sinf(a*5+1)-.05f*sinf(a*11);hole=fmaxf(hole,.1f-c.y);
  int m=(fabsf(c.y)>.35f&&r>.70f)?WOOD:(c.y>.4f?BEARD:(rope>.012f?HOLE:SKIN));if(-hole>k){k=-hole;m=HOLE;}U(k*.8f,m);
 }
 if(0){f sw2=sw;d+=sw2;}
 for(int s=0;s<2;s++){V a=s?v(-1.35f,-.98f,.50f):v(-1.20f,-.98f,1.25f),b=s?v(-.45f,-.98f,.95f):v(-.50f,-.98f,.62f);U(fminf(cap(p,a,b,.05f,.055f),len(sub(p,b))-.105f),WOOD);}
 // рукоять меча в снегу
 *o=id;return d;
}
/* ---- руины ---- */
enum{BIRCHM=58};
static f jag(f x,f k){return .5f*fbm(x*2.3f+k,k)+.12f*floorf(3*h2((int)floorf(x*3.f+50),(int)k));}
static f ruin(V p,int*o){
 f d=1e9;int id=0;
 f g=p.y+.0f-.25f*fbm(p.x*.35f,p.z*.35f)-.04f*fbm(p.x*2.5f,p.z*2.5f)+.12f;U(g*.7f,SNOW);
 // большая арка
 {V c=sub(p,v(.35f,0,-3.0f));f k=box(sub(c,v(0,2.6f,0)),v(2.55f,2.9f,.55f),.02f);f hw=1.45f;
  f op=c.y<2.7f?fabsf(c.x)-hw:hypotf(c.x,(c.y-2.7f)*.78f)-hw;k=fmaxf(k,-op);
  f topY=5.3f-1.0f*jag(c.x,3)-2.6f*ss(.25f,1.9f,c.x)-.6f*ss(-1.6f,-2.5f,c.x);k=fmaxf(k,(c.y-topY)*.5f);
  f gap=fabsf(c.x-.95f-.16f*sinf(c.y*7))-.26f;gap=fmaxf(gap,3.2f-c.y);k=fmaxf(k,-gap);
  f arch=fabsf(op)-.16f;arch=fmaxf(arch,fabsf(c.z)-.68f);arch=fmaxf(arch,(c.y-topY+.1f)*.5f);arch=fmaxf(arch,-gap);k=fminf(k,arch);
  f row=c.y*2.4f;f fr=row-floorf(row);f xx=c.x*1.5f+.5f*((int)floorf(row)&1);f fx=xx-floorf(xx);f j=fminf(fminf(fr,1-fr)*.42f,fminf(fx,1-fx)*.66f);k+=.03f*ss(.05f,.01f,j);U(k*.7f,STONE);}
 // колонны вдоль дороги
 for(int i=0;i<5;i++){static const f X[]={-2.35f,2.75f,-3.9f,4.4f,-5.2f},Z[]={-1.2f,-1.0f,-6.6f,-6.0f,-9.f},H[]={.9f,1.7f,3.0f,2.6f,3.3f};V c=sub(p,v(X[i],0,Z[i]));if(i==0)c=rz(c,.10f);
  f a=atan2f(c.x,c.z);f k=hypotf(c.x,c.z)-.34f+.025f*cosf(a*10);k=fmaxf(k,(c.y-H[i]-.25f*sinf(a*2+i)-.1f*sinf(a*5))*.6f);k=fminf(k,box(sub(c,v(0,.12f,0)),v(.5f,.2f,.5f),.03f));U(k*.7f,STONE);}
 // обломки
 for(int i=0;i<9;i++){V c=sub(p,v(-3.2f+i*.82f+.4f*h2(i,1),.08f,-1.6f+2.4f*h2(i,2)-(i%3==0?1.6f:0)));if(fabsf(c.x+p.x-c.x)<.0f)continue;c=ry(c,i*1.3f);c=rz(c,h2(i,5)-.5f);f s=.12f+.2f*h2(i,3);if(fabsf(p.x-c.x)<.0f)s=0;U(box(c,v(s*1.5f,s,s),.02f),STONE);}
 // дальний замок
 for(int i=0;i<4;i++){static const f X[]={-.75f,.15f,.95f,-1.5f},W[]={.42f,.62f,.30f,.25f},H[]={4.2f,3.1f,5.0f,2.6f};V c=sub(p,v(X[i]*1.5f+.2f,0,-13));f k=box(sub(c,v(0,H[i]*.5f,0)),v(W[i],H[i]*.5f,W[i]),.02f);k=fmaxf(k,-(box(sub(c,v(.1f,H[i]*.72f,W[i])),v(.07f,.2f,.3f),.0f)));if(i!=1){V r=sub(c,v(0,H[i],0));f co=(hypotf(r.x,r.z)*1.7f+r.y-.9f)*.45f;co=fmaxf(co,-r.y);if(i==2)co=fmaxf(co,-(r.x+.02f));k=fminf(k,co);}U(k,STONE);}
 *o=id;return d;
}

/* ---- примитивы ---- */
static f roof(V c,f w,f h,f dp,f rh){ // двускатная крыша вдоль z
 f k=rh/w;f a=(fabsf(c.x)*k+c.y-h-rh)/sqrtf(1+k*k);return fmaxf(fmaxf(a,fabsf(c.z)-dp),h-.06f-c.y);}
static f pat(int k,f u,f w){ // узоры вместо красок: 1 светло, 0 темно
 f a=u-floorf(u),b=w-floorf(w);
 switch(k%7){case 0:return a<.5f?1:0;case 1:return hypotf(a-.5f,b-.5f)<.30f?0:1;case 2:return ((int)floorf(u)+(int)floorf(w))&1?1:0;
 case 3:{f z=w+fabsf(a-.5f)*1.2f;z-=floorf(z);return z<.5f?1:0;}case 4:return hypotf(a-.5f,b-.5f)<.26f?1:0;case 5:return fabsf(a-.5f)+fabsf(b-.5f)<.36f?0:1;default:return b<.5f?1:0;}}
static f gone(f u,f w,f g){return h2((int)floorf(u*34),(int)floorf(w*34))<g?1.f:0.f;}
/* ---- город ---- */
static f city(V p,int*o){
 f d=1e9;int id=0;f g=p.y-.04f*fbm(p.x*2.5f,p.z*2.5f)+.06f;U(g*.8f,GROUND);
 {V c=sub(p,v(.35f,0,-3.0f));f hw=1.45f;f k=box(sub(c,v(0,2.4f,0)),v(2.55f,2.9f,.55f),.02f);f op=c.y<2.7f?fabsf(c.x)-hw:hypotf(c.x,(c.y-2.7f)*.78f)-hw;k=fmaxf(k,-op);
  f m=c.x*1.55f;m-=floorf(m);f top=5.0f+(m<.55f?.32f:0);k=fmaxf(k,c.y-top);
  f a=fabsf(op)-.16f;a=fmaxf(a,fabsf(c.z)-.68f);a=fmaxf(a,c.y-4.95f);k=fminf(k,a);
  f row=c.y*2.4f,fr=row-floorf(row),xx=c.x*1.5f+.5f*((int)floorf(row)&1),fx=xx-floorf(xx);f j=fminf(fminf(fr,1-fr)*.42f,fminf(fx,1-fx)*.66f);k+=.03f*ss(.05f,.01f,j);U(k*.6f,STONE);
  // знамёна на воротах
  for(int s=-1;s<=1;s+=2){V b=sub(c,v(s*2.0f,3.55f,.72f));f wv=.05f*sinf(b.y*4-T+s);f k2=box(sub(b,v(0,0,wv)),v(.36f,1.05f+.0f,.03f),0);k2=fmaxf(k2,-(b.y+1.05f-.45f*fabsf(b.x))*.8f+.0f);if(k2*.7f<d){d=k2*.7f;id=PAT;GK=s<0?3:5;GU=b.x*2.8f+.5f;GV=b.y*2.8f;}}
 }
 for(int i=0;i<2;i++){V c=sub(p,v(i?2.9f:-2.45f,0,-1.0f));f a=atan2f(c.x,c.z);f k=hypotf(c.x,c.z)-.24f+.018f*cosf(a*10);k=fmaxf(k,c.y-2.6f);k=fminf(k,box(sub(c,v(0,.12f,0)),v(.4f,.2f,.4f),.03f));k=fminf(k,box(sub(c,v(0,2.65f,0)),v(.34f,.1f,.34f),.03f));U(k*.8f,STONE);
  U(cap(c,v(0,2.7f,0),v(0,4.1f,0),.03f,.03f),WOOD);f fx=c.x;f wv=.12f*sinf(fx*5-T+i*2)*ss(0,.5f,fx);V b=sub(c,v(.48f,3.75f+wv*.6f,wv));f k2=box(b,v(.46f,.27f,.03f),0);k2=fmaxf(k2,(-(fabsf(b.y)*1.2f)+b.x-.18f)*.6f*1.f);if(k2*.6f<d){d=k2*.6f;id=PAT;GK=i?0:2;GU=b.x*4;GV=b.y*4;}}
 // дома за воротами
 for(int i=0;i<5;i++){static const f X[]={-1.0f,1.75f,-2.6f,3.3f,.35f},Z[]={-6.6f,-6.9f,-8.5f,-8.6f,-10.5f},H[]={1.25f,1.45f,1.7f,1.9f,2.0f};V c=sub(p,v(X[i],0,Z[i]));f k=box(sub(c,v(0,H[i]*.5f,0)),v(.72f,H[i]*.5f,.8f),.01f);U(k,HOUSE);U(roof(c,.86f,H[i],.9f,.85f),WOOD);U(box(sub(c,v(.45f,H[i]+.75f,.2f)),v(.09f,.35f,.09f),0),STONE);}
 // замок
 for(int i=0;i<5;i++){static const f X[]={-.75f,.25f,1.35f,-1.7f,2.2f},W[]={.42f,.72f,.36f,.30f,.3f},H[]={4.6f,4.0f,5.4f,3.4f,3.7f};V c=sub(p,v(X[i]*1.15f+.2f,0,-13));f k=box(sub(c,v(0,H[i]*.5f,0)),v(W[i],H[i]*.5f,W[i]),.02f);V r=sub(c,v(0,H[i],0));f co=(hypotf(r.x,r.z)*1.9f+r.y-1.25f)*.42f;co=fmaxf(co,-r.y);U(k,STONE);U(co,WOOD);
  U(cap(r,v(0,1.1f,0),v(0,1.9f,0),.03f,.03f),FIG);V b=sub(r,v(.34f,1.72f+.05f*sinf(r.x*7-T+i),0));f fl=box(b,v(.32f,.15f,.05f),0);fl=fmaxf(fl,(fabsf(b.y)*2+b.x-.3f)*.4f);U(fl,FIG);}
 // люди
 for(int i=0;i<4;i++){static const f X[]={-.45f,.75f,.15f,1.25f},Z[]={-1.4f,-.6f,-4.4f,-2.6f};f w=T+i*1.7f;V c=sub(p,v(X[i]+.25f*sinf(T*1.f+i*1.6f)*.6f,.03f*fabsf(sinf(w*3)),Z[i]));f k=(hypotf(c.x,c.z)-mix(.24f,.09f,ss(.0f,.72f,c.y)))*.7f;k=fmaxf(k,fmaxf(c.y-.74f,-c.y));U(k,i&1?CLOTH:FIG);U(len(sub(c,v(0,.84f,0)))-.115f,i&1?BEARD:SKIN);if(i==1)U(ell(sub(c,v(0,.93f,0)),v(.2f,.05f,.2f)),FIG);if(i==0){U(box(sub(c,v(.24f,.42f,.05f)),v(.13f,.09f,.1f),.02f),WOOD);}}
 *o=id;return d;}
/* ---- ткани ---- */
static f cloths(V p,int*o){
 f d=1e9;int id=0;U((p.y-.05f*fbm(p.x*2,p.z*2))*.8f,GROUND);
 static const f X[]={-1.75f,.05f,1.85f,-1.0f,1.05f,-2.4f,0.f,2.4f},Z[]={0,0,0,-2.1f,-2.1f,-4.3f,-4.3f,-4.3f};
 for(int i=0;i<8;i++){V c=sub(p,v(X[i],2.55f,Z[i]));f dn=cl(-c.y,0,2.2f);f w=.17f*dn*sinf(c.x*2.6f-T+i*1.9f+dn)+.15f*dn*dn*(.6f+sinf(T+i*1.1f))+.05f*sinf(c.x*9+i-T)*ss(0,.4f,dn);f L=1.60f+.12f*sinf(i*2.3f)-.13f*(1+sinf(T+i*1.1f))+.06f*sinf(c.x*4-T+i);
  f k=box(sub(c,v(0,-L*.5f,w)),v(.80f,L*.5f,.022f),0)*.42f;if(k<d){d=k;id=PAT;static const int K[]={0,1,3,5,2,4,6,0};GK=K[i];GU=c.x*3.6f+.5f;GV=(c.y+w*.2f)*3.6f;}}
 for(int r=0;r<3;r++){f z=-r*2.1f-(r==2?.1f:0);U(hypotf(p.y-2.56f+.02f*p.x*p.x*0,p.z-z)-.028f,FIG);for(int s=-1;s<=1;s++)U(cap(p,v(s*2.75f*(r==0?1:1.15f)+(s==0?-.88f:0),0,z),v(s*2.75f*(r==0?1:1.15f)+(s==0?-.88f:0),2.75f,z),.05f,.045f),WOOD);}
 // чан и красильщик
 {V c=sub(p,v(1.15f,.36f,1.25f));f k=cylY(c,.50f,.36f);k=fmaxf(k,-cylY(sub(c,v(0,.25f,0)),.42f,.3f));f a=atan2f(c.x,c.z)*3.2f;a-=roundf(a);k+=.012f*ss(.1f,.03f,fabsf(a));U(k*.8f,WOOD);U(cylY(sub(c,v(0,.12f,0)),.43f,.05f)+.01f*sinf(c.x*20+T*2),DARK);U(fmaxf(fabsf(hypotf(c.x,c.z)-.505f)-.02f,fabsf(fabsf(c.y)-.2f)-.035f),METAL);
  f sx=.24f*cosf(T),sz=.24f*sinf(T);V m=sub(p,v(.22f,0,1.1f));f by=.0f;f body=(hypotf(m.x+(m.y-.5f)*-.10f,m.z)-mix(.30f,.17f,ss(.1f,1.15f,m.y)))*.7f;body=fmaxf(body,fmaxf(m.y-1.2f-by,-m.y));U(body,CLOTH);V hd=sub(m,v(.12f,1.42f,.05f));U(ell(hd,v(.17f,.21f,.19f)),SKIN);U(fmaxf(ell(sub(hd,v(-.02f,.05f,-.01f)),v(.20f,.20f,.215f)),-(hd.y-.03f)),DARK);U(ell(sub(hd,v(.12f,-.17f,.06f)),v(.10f,.15f,.1f)),BEARD);
  V hand=v(.62f+sx*.25f,1.02f,1.30f+sz*.25f);U(cap(p,v(.42f,1.12f,1.25f),hand,.085f,.06f),CLOTH);U(cap(p,v(1.15f+sx,.45f,1.25f+sz),add(hand,mul(sub(hand,v(1.15f+sx,.45f,1.25f+sz)),.45f)),.028f,.028f),WOOD);}
 *o=id;return d;}
/* ---- королева, лицом ---- */
static f queen(V p,int*o){
 f d=1e9;int id=0;f br=.012f*sinf(T);V h=sub(p,v(0,.72f+br,0));h=ry(h,-.34f);h=rx(h,mix(.20f,.0f,ss(.25f,.8f,PP)));
 {f k=ell(h,v(.50f,.66f,.54f));k=smin(k,ell(sub(h,v(0,-.42f,.14f)),v(.25f,.26f,.32f)),.22f);k=smin(k,cap(h,v(0,.12f,.50f),v(0,-.13f,.615f),.035f,.062f),.07f);k=smin(k,ell(sub(h,v(0,-.33f,.485f)),v(.13f,.055f,.06f)),.05f);
  if(k*.8f<d){d=k*.8f;id=FACE;GK=0;GU=h.x;GV=h.y;if(h.z<0)GU=9;}}
 U(cap(p,v(0,.25f,-.05f),v(0,-.55f,-.08f),.21f,.25f),SKIN);
 {V c=sub(h,v(0,.10f,-.12f));f k=ell(c,v(.63f,.76f,.62f))-.018f*sinf(atan2f(c.x,c.y)*24);f cut=h.z-.10f-.30f*ss(.25f,.62f,h.y)+.25f*ss(.35f,.6f,fabsf(h.x));k=fmaxf(k,cut*.7f);U(k*.7f,HAIR);
  for(int s=-1;s<=1;s+=2){V a=v(s*.52f,-.02f,.02f),b=v(s*.60f,-1.75f,.52f);f t=cl((-h.y)/1.7f,0,1);U((cap(h,a,b,.16f,.11f)-.035f*fabsf(sinf(h.y*11+s*h.x*6)))*.6f,HAIR);U(len(sub(h,v(s*.58f,-1.45f,.43f)))-.12f+0*t,METAL);}}
 {V c=sub(h,v(0,.50f,-.06f));c=rx(c,-.10f);f rr=hypotf(c.x,c.z*1.02f);f k=fmaxf(fabsf(rr-.545f)-.035f,fabsf(c.y)-.085f);U(k*.8f,METAL);f a=atan2f(c.x,c.z),st=6.28318f/11;f q=roundf(a/st);f A=q*st;V e=ry(c,A);f big=((int)fabsf(q)&1)?.42f:.66f;U(cap(e,v(0,.05f,.55f),v(0,big,.64f),.052f,.016f)*.8f,METAL);U(len(sub(e,v(0,big+.05f,.645f)))-.062f,METAL);U(len(sub(e,v(0,0,.585f)))-.05f,METAL);}
 {V c=sub(p,v(0,.18f,-.42f));f a=atan2f(c.x,c.y),r=hypotf(c.x,c.y);f k=box(v(r-.75f,0,c.z+.10f*sinf(a*26)*ss(.4f,1.3f,r)),v(.74f+.05f*fabsf(sinf(a*13)),.1f,.035f),0);k=fmaxf(k,-c.y-.95f+.5f*fabsf(c.x));if(k*.6f<d){d=k*.6f;id=PAT;GK=r>1.17f?4:0;GU=r>1.17f?a*26/6.28318f*1.f:a*26/6.28318f;GV=r>1.17f?(r-1.17f)*3.4f+.02f:0;}}
 {V c=sub(p,v(0,-1.55f+br,-.08f));f a=atan2f(c.x,c.z);f k=ell(c,v(1.42f,1.12f,.80f))-.035f*sinf(a*11)*ss(.6f,-.4f,c.y);if(k*.7f<d){d=k*.7f;id=PAT;GK=5;GU=a*5.0f+.5f;GV=c.y*3.2f;}
  f e=fabsf(c.x)-.20f-.10f*cl(-c.y,-1,1);f z=ell(c,v(1.45f,1.15f,.845f));if(0){d=fmaxf(z,e)*.7f;id=CLOTH;}
  U(len(sub(p,v(0,-.62f,.44f)))-.135f,METAL);}
 *o=id;return d;}
/* ---- кража: королева со спины ---- */
static V ORB;
static f steal(V p,int*o){
 f d=1e9;int id=0;f lf=ss(.05f,.45f,PP);
 // балюстрада
 {V c=sub(p,v(0,0,.55f));f x=c.x*2.6f;f q=(x-roundf(x))/2.6f;f k=hypotf(q,c.z)-.075f-.045f*cosf((c.y-.35f)*9);k=fmaxf(k,fabsf(c.y-.38f)-.36f);U(k*.6f,STONE);U(box(sub(c,v(0,.82f,0)),v(6,.075f,.17f),.02f),STONE);U(box(sub(c,v(0,-.05f,0)),v(6,.1f,.2f),.02f),STONE);}
 // фигура
 V b=sub(p,v(-.42f,-.3f,1.35f));{f a=atan2f(b.x,b.z);f k=(hypotf(b.x,b.z*1.15f)-mix(.95f,.24f,ss(-.1f,1.72f,b.y))-.045f*sinf(a*12+.5f*sinf(T))*ss(1.7f,.4f,b.y))*.6f;k=fmaxf(k,fmaxf(b.y-1.80f,-b.y-.4f));if(k<d){d=k;id=PAT;GK=5;GU=a*4.0f+.5f;GV=b.y*3.0f;}
  U(ell(sub(b,v(0,1.68f,0)),v(.42f,.17f,.22f)),CLOTH);f hr=ell(sub(b,v(0,2.08f,.02f)),v(.23f,.29f,.25f));hr=smin(hr,cap(b,v(0,1.95f,.14f),v(.02f,.85f,.50f),.17f,.07f),.1f)-.01f*sinf(b.x*70);U(hr*.7f,HAIR);
  V c=sub(b,v(0,2.24f,0));f k2=fmaxf(fabsf(hypotf(c.x,c.z)-.215f)-.022f,fabsf(c.y)-.045f);U(k2,METAL);f ac=atan2f(c.x,c.z),st=6.28318f/9;V e=ry(c,roundf(ac/st)*st);U(cap(e,v(0,.02f,.215f),v(0,.27f,.25f),.028f,.008f),METAL);U(len(sub(e,v(0,.29f,.25f)))-.032f,METAL);}
 f A=mix(-1.25f,.95f,lf);V sh=v(-.42f+.36f,1.38f,1.32f);V el=add(sh,v(.46f*cosf(A*.7f),.46f*sinf(A*.7f),-.10f));V hn=add(el,v(.46f*cosf(A),.46f*sinf(A),-.14f));
 U(cap(p,sh,el,.13f,.12f),CLOTH);U(cap(p,el,hn,.13f,.17f)-.0f,CLOTH);U(cap(p,hn,add(hn,v(.10f*cosf(A),.12f,-.04f)),.055f,.05f),SKIN);for(int i=0;i<3;i++)U(cap(p,add(hn,v(.05f+i*.035f,.10f,0)),add(hn,v(-.02f+i*.09f,.27f,-.02f)),.026f,.016f),SKIN);
 ORB=add(hn,v(.12f,.62f,-.05f));f R=.40f*ss(.35f,1,PP);if(R>.01f)U(len(sub(p,ORB))-R-.012f*sinf(p.x*22+T)*sinf(p.y*21-T),LIT);
 // город внизу
 for(int i=0;i<9;i++){f x=-5.4f+i*1.35f;f H=.7f+1.5f*h2(i,8);V c=sub(p,v(x,-1.4f,-7-1.6f*h2(i,3)));f w=.42f+.2f*h2(i,2);U(box(sub(c,v(0,H*.5f,0)),v(w,H*.5f+.5f,w),0),SKYL);if(i&1){U(roof(c,w+.08f,H,w+.1f,.7f),SKYL);}else{V r=sub(c,v(0,H,0));f co=(hypotf(r.x,r.z)*1.9f+r.y-1.2f)*.42f;U(fmaxf(co,-r.y),SKYL);}}
 *o=id;return d;}
/* ---- три лица ---- */
static f faces(V p,int*o){
 f d=1e9;int id=0;
 for(int i=0;i<3;i++){static const f X[]={-1.18f,.02f,1.17f},Y[]={.05f,.20f,-.42f},Sc[]={1,1.06f,.86f};f g=ss(.06f+i*.31f,.30f+i*.31f,PP);V q=mul(sub(p,v(X[i],Y[i]+.012f*sinf(T+i*2),i==2?.35f:0)),1/Sc[i]);f z=1e9;int zi=0;f pu=0,pv=0;
  V h=ry(q,(i-1)*-.16f);h=rx(h,g*.10f);
  #define W(D,I) {f _z=(D);if(_z<z){z=_z;zi=I;}}
  f k=ell(h,v(.42f,.54f,.44f));k=smin(k,ell(sub(h,v(0,-.33f,.10f)),v(.24f,.23f,.27f)),.15f);k=smin(k,cap(h,v(0,.06f,.40f),v(0,-.10f,mix(i==1?.55f:.50f,.36f,g)),.03f,i==1?.07f:.05f),.06f);if(k*.8f<z){z=k*.8f;zi=FACE;pu=h.z<0?9:h.x;pv=h.y;}
  W(cap(q,v(0,-.4f,-.05f),v(0,-.95f,-.05f),.17f,.2f),SKIN);
  if(i==0){f s=ell(sub(h,v(0,.06f,-.10f)),v(.54f,.62f,.52f));f in=ell(sub(h,v(0,-.02f,.35f)),v(.36f,.47f,.6f));s=fmaxf(s,-in);W(s*.8f,CLOTH);W(ell(sub(h,v(.0f,-.55f,.24f)),v(.17f,.11f,.12f)),CLOTH);}
  if(i==1){f s=fmaxf(ell(sub(h,v(0,.16f,-.04f)),v(.50f,.50f,.50f)),-(h.y-.24f));W(s*.8f,DARK);W((hypotf(hypotf(h.x,h.z+.03f)-.46f,(h.y-.25f)*1.0f)-.075f),MAIL);
   f bw=.40f-.30f*ss(-.25f,-1.05f,h.y);f bd=(hypotf(h.x,(h.z-.16f)*1.25f)-bw-.03f*sinf(h.x*32+3*sinf(h.y*6)))*.5f;bd=fmaxf(bd,fmaxf(h.y+.27f+.0f,-h.y-1.05f));W(bd,BEARD);W(cap(v(fabsf(h.x),h.y,h.z),v(.02f,-.20f,.50f),v(.26f,-.30f,.36f),.055f,.03f),BEARD);}
  if(i==2){f s=ell(sub(h,v(0,.14f,-.08f)),v(.50f,.50f,.50f))-.05f*sinf(h.x*17)*sinf(h.y*17+1)*sinf(h.z*17);s=fmaxf(s,(h.z-.16f-.28f*ss(.22f,.4f,h.y)));W(s*.6f,HAIR);for(int s2=-1;s2<=1;s2+=2)W(ell(sub(h,v(s2*.42f,-.04f,.0f)),v(.06f,.11f,.09f)),SKIN);}
  {V c=sub(q,v(0,-1.62f,-.05f));f a=atan2f(c.x,c.z);f e=ell(c,v(.74f,.95f,.5f))-.02f*sinf(a*14);W(e*.7f,i==1?CLOTH:PAT);if(zi==PAT){pu=i==0?a*5:c.y*6;pv=i==0?c.y*4:0;}}
  z*=Sc[i];if(z<d){d=z;id=zi;GU=pu;GV=pv;GK=zi==PAT?(i==0?1:0):i+1;}
 }
 *o=id;return d;}
/* ---- ночная улица ---- */
static f street(V p,int*o){
 f d=1e9;int id=0;U((p.y+.03f*fbm(p.x*4,p.z*4))*.9f,GROUND);
 for(int j=0;j<4;j++)for(int s=-1;s<=1;s+=2){f H=2.1f+1.1f*h2(j,s+4);f x=s*(2.05f+.18f*h2(j,s+9));V c=sub(p,v(x,0,-.6f-2.5f*j-(s>0?.6f:0)));f k=box(sub(c,v(0,H*.5f,0)),v(.95f,H*.5f,1.12f),.01f);k=fminf(k,box(sub(c,v(0,H*.78f,0)),v(1.06f,H*.24f,1.18f),.01f));if(k<d){d=k;id=HOUSE;GK=j*2+(s>0);}
  V r=v(c.z,c.y,c.x);U(roof(r,1.28f,H,1.16f,1.25f),WOOD);U(box(sub(c,v(-s*.3f,H+1.05f,.55f)),v(.13f,.5f,.13f),0),STONE);}
 {V c=sub(p,v(.1f,0,-13));U(box(sub(c,v(0,2.6f,0)),v(.8f,2.6f,.8f),0),STONE);V r=sub(c,v(0,5.2f,0));f co=(hypotf(r.x,r.z)*2.4f+r.y-2.6f)*.36f;U(fmaxf(co,-r.y),WOOD);}
 // фонарь и ведро
 {V c=sub(p,v(-.78f,0,.55f));U(cap(c,v(0,0,0),v(0,1.55f,0),.035f,.03f),FIG);U(box(sub(c,v(0,1.72f,0)),v(.10f,.15f,.10f),.01f),FIG);U(cylY(sub(p,v(.55f,.14f,.9f)),.13f+.1f*(p.y-.14f),.13f)*.8f,WOOD);}
 *o=id;return d;}
/* ---- шлем в пепле ---- */
static f wake(V p,int*o){
 f d=1e9;int id=0,h;f g=p.y+.62f-.22f*fbm(p.x*1.1f+2,p.z*1.1f)-.05f*fbm(p.x*5,p.z*5);g=smin(g,ell(sub(p,v(.55f,-.75f,.35f)),v(1.0f,.42f,.6f)),.25f);U(g*.7f,SNOW);
 V q=sub(p,v(-.05f,.02f+.02f*sinf(T)*PP,0));q=rz(q,.95f-.12f*ss(.5f,1,PP));q=ry(q,-.12f);q=rx(q,.10f);f k=helm(q,&h);if(k<d){d=k;id=h;}if(h==HOLE&&id==HOLE){GU=q.x;GV=q.y+.05f*fabsf(q.x);GK=1;}
 {V c=sub(p,v(1.45f,-.38f,-.55f));for(int i=0;i<3;i++){V e=add(c,v(-.28f*i,.02f*i,0));f z=ell(e,v(.5f,.62f,.62f));z=fmaxf(z,-(e.x-.06f));z-=.02f*ss(.07f,.0f,e.x-.05f);U(z*.7f,METAL);}}
 for(int i=0;i<5;i++){V c=sub(p,v(-2.3f+i*1.15f,-.35f,-2.2f-.5f*h2(i,2)));c=ry(c,i*1.1f);c=rz(c,h2(i,6)*.8f-.4f);U(box(c,v(.4f,.28f+.4f*h2(i,3),.3f),.03f),STONE);}
 *o=id;return d;}
/* ---- фигура рыцаря в рост, лицом к +z ---- */
static f WD=1e9f;static int WH=0;
static f man(V p,f ph,f go,f stoop,int*o){
 f d=1e9;int id=0,h;f bob=.03f*go*cosf(2*ph);V b=sub(p,v(0,bob,0));
 V u=sub(b,v(0,.95f,0));u=rx(u,-stoop);u=add(u,v(0,.95f,0));
 {V q=mul(sub(u,v(0,1.80f,.03f)),1/.215f);q=rx(q,-.12f);f k=helm(q,&h)*.215f;U(k,h);}
 U((ell(sub(u,v(0,1.33f,0)),v(.235f,.33f,.185f)))*.9f,METAL);U(fmaxf((hypotf(u.x,u.z)-mix(.27f,.17f,ss(.72f,1.05f,u.y))-.012f*sinf(atan2f(u.x,u.z)*12))*.7f,fmaxf(u.y-1.08f,.70f-u.y)),MAIL);
 for(int s=-1;s<=1;s+=2){f a=ph+(s>0?0:3.14159f);f th=.46f*go*sinf(a)+.02f,kb=.10f+.80f*go*fmaxf(0,cosf(a)*.85f+.05f);V hp=v(s*.115f,.93f+bob,0);V kn=add(hp,v(0,-.45f*cosf(th),.45f*sinf(th)));f sa=th-kb;V an=add(kn,v(0,-.44f*cosf(sa),.44f*sinf(sa)));
  U(cap(p,hp,kn,.115f,.085f),DARK);U(cap(p,kn,an,.088f,.062f),METAL);U(len(sub(p,kn))-.10f,METAL);f fa=sa*.8f;V to=add(an,v(0,-.03f+.17f*sinf(fa),.19f));U(cap(p,add(an,v(0,-.02f,-.03f)),to,.062f,.045f),METAL);
  f aa=-.42f*go*sinf(a)+.05f;V sh=v(s*.29f,1.50f,0);V e=add(sh,v(s*.05f,-.29f*cosf(aa),.29f*sinf(aa)));f a2=aa+.30f+.18f*go;V w=add(e,v(0,-.27f*cosf(a2),.27f*sinf(a2)));U(cap(u,sh,e,.085f,.07f),DARK);U(cap(u,e,w,.075f,.055f),METAL);U(len(sub(u,w))-.075f,METAL);
  V c=sub(u,v(s*.29f,1.52f,0));for(int i=0;i<3;i++){V q=add(c,v(0,.065f*i-.03f,0));f z=ell(q,v(.155f-.01f*i,.13f,.165f));z=fmaxf(z,-(q.y+.02f));z-=.006f;U(z*.8f,METAL);}}
 {V c=sub(u,v(0,1.05f,-.16f));f t=cl((1.60f-u.y)/1.35f,0,1);f sw=(.16f+.28f*go)*t*t+.05f*go*t*sinf(ph*2-t*5);c.z+=sw;f k=(hypotf(c.x,c.z*2.1f)-mix(.21f,.40f,t)-.028f*sinf(c.x*26+ph*go)*t)*.42f;k=fmaxf(k,fmaxf(u.y-1.62f,.30f+.05f*sinf(c.x*21)-u.y));k=fmaxf(k,(c.z-.09f)*.6f);U(k,CLOTH);}
 {V c=sub(u,v(.10f,1.25f,-.34f));c=rz(c,-.55f);f bl=box(sub(c,v(0,-.32f,0)),v(.045f,.55f,.016f),0);U(bl,METAL);U(box(sub(c,v(0,.25f,0)),v(.15f,.02f,.022f),.01f),METAL);U(cap(c,v(0,.25f,0),v(0,.50f,0),.022f,.022f),DARK);U(len(sub(c,v(0,.53f,0)))-.042f,METAL);}
 if(d<WD){WD=d;WH=0;} *o=id;return d;}
static f walk(V p,int*o){
 f d=1e9;int id=0,m;f X=p.x+T/6.28318f*4.8f; // мир бежит назад
 U((p.y-.06f*fbm(0,p.z*3)-.03f*sinf(X*6.28318f/4.8f*3)*ss(0,-1,p.z)-.02f*sinf(X*6.28318f/4.8f*7+p.z*3))*.7f,SNOW);
 V q=v(-p.z,p.y,p.x);f k=man(q,T*3,.9f,.16f,&m);if(k<d){d=k;id=m;}
 // повторяющийся мир: мёртвые деревья, обломки
 for(int i=0;i<4;i++){static const f B[]={.6f,2.1f,3.3f,4.2f},Z[]={-2.6f,-4.4f,-3.2f,-5.6f};f x=X-B[i];x-=4.8f*roundf(x/4.8f);V c=v(x,p.y,p.z-Z[i]);
  if(i!=2){f s=i==1?1.35f:1.1f;c=mul(c,1/s);f tr=cap(c,v(0,-.1f,0),v(.10f,1.35f,0),.10f,.05f);tr=smin(tr,cap(c,v(.10f,1.3f,0),v(-.22f,2.25f,.1f),.05f,.012f),.05f);tr=smin(tr,cap(c,v(.05f,.95f,0),v(.62f,1.75f,-.1f),.045f,.012f),.05f);tr=fminf(tr,cap(c,v(.38f,1.40f,-.05f),v(.40f,1.95f,0),.026f,.008f));tr=fminf(tr,cap(c,v(-.06f,1.75f,.05f),v(-.52f,2.0f,.1f),.026f,.008f));U(tr*s,WOOD);}
  else{f w=box(sub(c,v(0,.5f,0)),v(.7f,.75f-.0f,.14f),.02f);w=fmaxf(w,(c.y-.55f-.45f*h2((int)floorf((c.x+5)*4),3))*.6f);w=fmaxf(w,-box(sub(c,v(-.1f,.45f,0)),v(.15f,.22f,.5f),0));U(w,STONE);}}
 // колья вдоль дороги спереди
 {f x=X-1.5f;x-=2.4f*roundf(x/2.4f);V c=v(x,p.y,p.z-1.05f);U(cap(c,v(0,-.1f,0),v(.07f,.42f,0),.05f,.035f),WOOD);}
 *o=id;return d;}
/* ---- пустая вывеска ---- */
static f sign(V p,int*o){
 f d=1e9;int id=0,m;U((p.y-.10f*fbm(p.x*1.2f,p.z*1.2f))*.75f,SNOW);
 {V q=sub(p,v(-1.05f,0,.45f));q=ry(q,-2.45f);f k=man(q,0,0,-.04f,&m);if(k<d){d=k;id=m;}}
 U(cap(p,v(1.55f,-.1f,0),v(1.50f,3.55f,0),.095f,.08f),WOOD);U(cap(p,v(1.75f,3.25f,0),v(-.35f,3.33f,0),.065f,.05f),WOOD);U(cap(p,v(1.5f,2.55f,0),v(.75f,3.25f,0),.045f,.045f),WOOD);
 {V c=sub(p,v(.42f,3.27f,0));c=rz(c,.13f*sinf(T));c=rx(c,.10f*sinf(T+1));for(int s=-1;s<=1;s+=2){f y=c.y*9;f q=fabsf((y-roundf(y))/9);U(hypotf(hypotf(c.x-s*.50f,q)-.028f,c.z)-.013f+(c.y>.0f||c.y<-.5f?.3f:0),FIG);}
  V b=sub(c,v(0,-.95f,0));f k=box(b,v(.74f,.46f,.05f),.03f);k=fmaxf(k,-(.0f+hypotf(b.x-.76f,b.y+.50f)-.14f));U(k,BEARD);f fr=fmaxf(box(b,v(.78f,.50f,.075f),.03f),-box(b,v(.67f,.39f,.2f),.0f));U(fr,WOOD);}
 // стена трактира
 {V c=sub(p,v(1.1f,0,-2.6f));f k=box(sub(c,v(0,1.2f,0)),v(2.4f,1.7f,.18f),.02f);k=fmaxf(k,(c.y-1.5f-.9f*jag(c.x*.8f,7)-.3f*c.x*.5f)*.55f);k=fmaxf(k,-box(sub(c,v(-.9f,.7f,0)),v(.36f,.85f,.5f),0));k=fmaxf(k,-box(sub(c,v(.7f,1.25f,0)),v(.30f,.30f,.5f),0));f row=c.y*3.2f,fr=row-floorf(row),xx=c.x*2+.5f*((int)floorf(row)&1),fx=xx-floorf(xx);k+=.025f*ss(.06f,.02f,fminf(fminf(fr,1-fr)*.31f,fminf(fx,1-fx)*.5f));U(k*.7f,STONE);}
 *o=id;return d;}
/* ---- колодец сверху ---- */
static f well(V p,int*o){
 f d=1e9;int id=0,m;f r=hypotf(p.x,p.z),a=atan2f(p.x,p.z);
 {f k=fmaxf(r-1.62f,-(r-1.10f));k=fmaxf(k,fabsf(p.y+.15f)-.22f);f u=a*13/6.28318f;u-=roundf(u);f j=fabsf(u)*6.28318f/13*r;k+=.05f*ss(.05f,.015f,j)-.03f*h2((int)roundf(a*13/6.28318f+20),3);U(k*.7f,STONE);}
 {f k=fmaxf(1.10f-r,p.y+.3f);f row=p.y*2.4f,u=a*9/6.28318f+.5f*((int)floorf(row)&1);row-=floorf(row);u-=roundf(u);k+=.04f*ss(.09f,.03f,fminf(fminf(row,1-row)*.4f,.5f-fabsf(u)));U(k*.7f,DARK);}
 U(fmaxf(p.y+.22f-.10f*fbm(p.x*3,p.z*3),1.3f-r)*.7f,SNOW);
 if(r<1.12f&&p.y<-1.0f){f rip=.035f*sinf(r*15-T*2);V q=p;q.x+=rip*p.x/(r+.1f);q.z+=rip*p.z/(r+.1f);
  for(int i=0;i<2;i++){f s=i?ss(.35f,.75f,PP):1;V c=i?v(mix(1.7f,.62f,s),mix(-3.6f,-3.0f,s),mix(-.55f,-.42f,s)):v(-.30f,-2.4f,.10f);V e=sub(q,c);V l=mul(v(e.x,-e.z,e.y),1/.66f);l=ry(l,i?.30f:-.18f);f k=helm(l,&m)*.66f;if(k<d){d=k;id=m==METAL?METAL:m;if(m==HOLE){GU=l.x;GV=l.y+.05f*fabsf(l.x);GK=i?2:0;}}
   V b=sub(e,v(0,-.30f,1.05f));U(ell(b,v(.95f,.35f,.46f)),i?CLOTH:METAL);}}
 {V c=sub(p,v(1.28f,.20f,1.05f));U(fmaxf(cylY(c,.26f+.05f*c.y,.22f),-cylY(sub(c,v(0,.1f,0)),.21f,.25f))*.8f,WOOD);U(fmaxf(fabsf(hypotf(c.x,c.z)-.275f)-.015f,fabsf(c.y-.05f)-.03f),METAL);}
 *o=id;return d;}
/* ---- перчатка ---- */
static f glove(V p,int*o){
 f d=1e9;int id=0;f lim=ss(.45f,.95f,PP);f tr=.03f*sinf(T*2)*(1-lim);
 {V c=sub(p,v(0,-.05f,0));f k=box(c,v(.50f+.05f*c.y,.52f,.16f),.14f);U(k,DARK);V e=sub(c,v(0,-.02f,.13f));f z=box(e,v(.47f+.05f*c.y,.46f,.10f),.09f)-.03f*(1-cl(e.x*e.x*4,0,1));if(z<d){d=z;id=PLATE;GU=e.x;GV=e.y;}}
 for(int i=0;i<4;i++){static const f L[]={.30f,.345f,.325f,.26f};V b=v(-.375f+.25f*i,.46f,.03f);f c=.10f+.30f*lim+tr*(i+1)+.04f*i;f an=c;V a=b;U(len(sub(p,b))-.145f,METAL);for(int j=0;j<3;j++){f l=L[i]*(1-.14f*j);V n=add(a,v((i-1.5f)*.05f,l*cosf(an),-l*sinf(an)));f k=cap(p,a,n,.118f-.012f*j,.108f-.012f*j);V m=add(a,mul(sub(n,a),.5f));k=fminf(k,ell(sub(p,add(n,v(0,0,.02f))),v(.128f-.012f*j,.085f,.12f)));(void)m;U(k,METAL);a=n;an+=c*1.1f+.05f;}}
 {V a=v(.46f,-.20f,.05f),b=v(.80f,.10f+tr,.05f),c=v(.92f-.10f*lim,.46f+tr*2-.08f*lim,-.02f);U(cap(p,a,b,.16f,.13f),METAL);U(cap(p,b,c,.125f,.10f),METAL);U(len(sub(p,b))-.15f,METAL);}
 {f y=p.y+.62f;f r=mix(.52f,.82f,ss(.0f,-1.1f,y));for(int i=0;i<4;i++)r+=.035f*ss(.05f,.0f,fabsf(y+.06f+.27f*i));f k=(hypotf(p.x,p.z*1.45f)-r)*.6f;k=fmaxf(k,fmaxf(y,-y-1.6f));f a=atan2f(p.x,p.z)*4;a-=roundf(a);U(k,METAL);U(len(v(a*.18f,y+.19f,0))-.03f+(p.z<0?1:0)+fabsf(hypotf(p.x,p.z*1.45f)-r)*.8f,METAL);}
 *o=id;return d;}
/* ---- холм над селом ---- */
static f hill(V p,int*o){
 f d=1e9;int id=0,m;f nr=.55f*ss(-1.4f,-4.5f,p.z)*3.4f;f g=p.y+.0f+nr-.12f*fbm(p.x*.9f,p.z*.9f)-.03f*fbm(p.x*4,p.z*4)-1.6f*ss(-13,-20,p.z)*fbm(p.x*.25f+1,2)*2;U(g*.6f,SNOW);
 for(int i=0;i<8;i++){static const f X[]={-2.5f,-.55f,.95f,2.75f,.35f,-3.4f,4.1f,2.4f},Z[]={-6.6f,-7.0f,-5.4f,-6.3f,-9.0f,-9.2f,-8.6f,-10.4f};V c=sub(p,v(X[i],-1.80f,Z[i]));c=ry(c,(h2(i,4)-.5f)*1.1f);f k=box(sub(c,v(0,.35f,0)),v(.55f,.42f,.45f),.01f);if(k<d){d=k;id=HOUSE;GK=20+i;GU=c.x;GV=c.y;}V r=v(c.z,c.y,c.x);U(roof(i&1?c:r,i&1?.66f:.58f,.74f,i&1?.55f:.68f,.52f),BEARD);U(box(sub(c,v(.28f,1.15f,0)),v(.07f,.25f,.07f),0),STONE);}
 // рыцарь падает
 {f a=ss(.18f,.42f,PP),b=ss(.55f,.80f,PP);V q=sub(p,v(-1.0f,.10f,.75f));q=ry(q,2.55f);q.y+=.42f*a*(1-b)+.0f;f ang=.35f*a+1.15f*b;q=rx(q,0);V z=sub(q,v(0,.05f,0));z=rx(z,-ang);z.y+=.05f;f k=man(z,.3f,.30f*(1-a),.12f+.25f*a,&m);k=fmaxf(k,-1e9f);if(k*.9f<d){d=k*.9f;id=m;}}
 *o=id;return d;}
static f petalKnight(V p,int*o){YAW=mix(-.30f,-1.05f,ss(.15f,.85f,PP));return knight(p,o);}

enum{ROOF=36,WALL,DOOR,DOORM,GLASS,LEAF,STRIPE,APRON,FLAME};
static int DIR=0,FRM=0;static f TW,TH2;
static V ro4(V p,int d){return d==0?p:d==1?v(-p.x,p.y,-p.z):d==2?v(p.z,p.y,-p.x):v(-p.z,p.y,p.x);}
/* ---- человечки ---- */
static f body(V p,int k,f ph,int walk,int*o){
 f d=1e9;int id=0,m;f bob=walk?.035f*fabsf(sinf(ph)):0;f sc=k==3?.80f:k==4?1.10f:k==5?.92f:k==9||k==12?.66f:k==19?.70f:k==14?1.12f:1;p=mul(p,1/sc);V b=sub(p,v(0,bob,0));if(k==5)b=add(b,v(0,0,-.12f*b.y*b.y*.6f));
 for(int s=-1;s<=1;s+=2){f a=walk?.17f*sinf(ph+(s>0?0:3.14159f)):0;f up=walk?.07f*fmaxf(0,cosf(ph+(s>0?0:3.14159f))):0;U(ell(sub(p,v(s*.15f,.09f+up,a+.03f)),v(.125f,.11f,.17f)),(k==0||k==20)?METAL:DARK);
  f arm=walk?-.16f*sinf(ph+(s>0?0:3.14159f)):0;V hnd=v(s*.40f,.46f,arm+.08f);U(cap(b,v(s*.30f,.86f,0),hnd,.105f,.095f),(k==0||k==20)?METAL:k==2?SKIN:k==4?SKIN:k==3?STRIPE:k==7||k==8?BEARD:k==9||k==11?SKIN:CLOTH);U(len(sub(b,hnd))-.10f,(k==0||k==20)?METAL:SKIN);}
 f a0=atan2f(b.x,b.z);f lo=k==0||k==20||k==3||k==4?.24f:.12f;f bd=(hypotf(b.x,b.z*1.12f)-mix(k==4?.40f:k==2||k==5?.42f:.36f,k==4?.33f:.24f,ss(.1f,.95f,b.y))-(k==1||k==5?.018f*sinf(a0*9):0))*.75f;bd=fmaxf(bd,fmaxf(b.y-.98f,lo-b.y));
 U(bd,(k==0||k==20)?MAIL:k==3?STRIPE:k==2?PAT:k==7||k==8||k==9?BEARD:k==10?PAT:CLOTH);if(k==2||k==4||k==11){f ap=bd-.022f;ap=fmaxf(ap,fmaxf(fabsf(b.x)-.21f,-b.z));U(ap,k==2?APRON:DARK);}
 if(k==0){U(ell(sub(b,v(0,.78f,0)),v(.33f,.27f,.27f)),METAL);for(int s=-1;s<=1;s+=2)U(ell(sub(b,v(s*.33f,.90f,0)),v(.17f,.13f,.17f)),METAL);
  V c=sub(b,v(0,.6f,-.20f-(walk?.06f:0)));f t=cl((.98f-b.y)/.8f,0,1);f k2=(hypotf(c.x,(c.z+.12f*t*(walk?1.5f:.6f))*1.9f)-mix(.26f,.38f,t)-.02f*sinf(c.x*22+ph))*.5f;k2=fmaxf(k2,fmaxf(b.y-.98f,.20f-b.y));k2=fmaxf(k2,(b.z+.05f)*.7f);U(k2,CLOTH);
  V q=mul(sub(b,v(0,1.29f,.02f)),1/.37f);f hd=helm(q,&m)*.37f;U(hd,m==HOLE?HOLE:METAL);if(b.z>0)U(box(sub(b,v(0,1.345f,.27f)),v(.21f,.032f,.12f),.0f),HOLE);}
 else if(k==20){U(ell(sub(b,v(0,.78f,0)),v(.33f,.27f,.27f)),METAL);for(int s=-1;s<=1;s+=2)U(ell(sub(b,v(s*.33f,.90f,0)),v(.17f,.13f,.17f)),METAL);V c=sub(b,v(0,.6f,-.20f));f t=cl((.98f-b.y)/.8f,0,1);f k2=(hypotf(c.x,(c.z+.07f*t)*1.9f)-mix(.26f,.38f,t))*.5f;k2=fmaxf(k2,fmaxf(b.y-.98f,.20f-b.y));k2=fmaxf(k2,(b.z+.05f)*.7f);U(k2,CLOTH);
  V h=sub(b,v(0,1.24f,.02f));U(ell(h,v(.27f,.32f,.28f)),SKIN);f ha=ell(sub(h,v(0,.10f,-.05f)),v(.32f,.31f,.32f))-.02f*sinf(h.x*20+h.z*9);ha=fmaxf(ha,-ell(sub(h,v(0,-.07f,.26f)),v(.25f,.28f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.105f,.01f,.262f)),v(.034f,.05f,.05f)),HOLE);f be=(hypotf(h.x,(h.z-.07f)*1.05f)-.235f)*.7f;be=fmaxf(be,fmaxf(h.y+.17f,-h.y-.33f));be=fmaxf(be,-h.z);U(be,DARK);
  V q=mul(sub(b,v(.40f,.40f,.26f)),1/.30f);q=rx(q,.5f);f hd=helm(q,&m)*.30f;U(hd,m==HOLE?HOLE:METAL);}
 else{V h=sub(b,v(0,1.24f,k==5?.05f:.02f));f hd=ell(h,v(.29f,.32f,.29f));U(hd,SKIN);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.115f,.01f,.275f)),v(.036f,k==5?.016f:.058f,.05f)),HOLE);
  if(k==1){f hoo=ell(sub(h,v(0,.05f,-.05f)),v(.38f,.42f,.36f));hoo=fmaxf(hoo,-ell(sub(h,v(0,.0f,.25f)),v(.25f,.29f,.35f)));U(hoo*.8f,CLOTH);U(cap(h,v(0,.38f,-.1f),v(0,.52f,-.30f),.12f,.04f),CLOTH);
   f be=(hypotf(h.x,(h.z-.17f)*1.2f)-mix(.05f,.22f,ss(-.85f,-.10f,h.y))-.02f*sinf(h.x*34))*.6f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.85f));U(be,BEARD);U(ell(sub(h,v(0,-.05f,.32f)),v(.07f,.07f,.08f)),SKIN);U(len(sub(h,v(-.115f,.02f,.27f)))-.085f,SNOW);U(len(sub(h,v(-.115f,.02f,.34f)))-.045f,HOLE);}
  if(k==2){f sc2=ell(sub(h,v(0,.04f,-.05f)),v(.35f,.38f,.34f));sc2=fmaxf(sc2,-ell(sub(h,v(0,-.03f,.24f)),v(.225f,.25f,.35f)));U(sc2,DARK);U(ell(sub(h,v(0,-.33f,.18f)),v(.15f,.08f,.1f)),DARK);}
  if(k==3){f ha=ell(sub(h,v(0,.10f,-.05f)),v(.36f,.34f,.35f))-.035f*sinf(h.x*20)*sinf(h.y*20)*sinf(h.z*20);ha=fmaxf(ha,-ell(sub(h,v(0,-.10f,.26f)),v(.25f,.26f,.32f)));U(ha*.7f,HAIR);}
  if(k==4){f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.27f-.02f*sinf(h.x*30))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.42f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);U(box(sub(h,v(0,.10f,.27f)),v(.19f,.025f,.05f),.01f),HAIR);}
  if(k==5){f sh=ell(sub(h,v(0,-.02f,-.07f)),v(.38f,.42f,.36f));sh=fmaxf(sh,-ell(sub(h,v(0,-.02f,.22f)),v(.225f,.26f,.35f)));U(sh,CLOTH);f sh2=(hypotf(b.x,b.z)-mix(.46f,.28f,ss(.55f,1.0f,b.y)))*.7f;sh2=fmaxf(sh2,fmaxf(b.y-1.0f,.62f-b.y));U(sh2,CLOTH);}
  if(k==8){f hoo=ell(sub(h,v(0,.05f,-.05f)),v(.39f,.42f,.37f));hoo=fmaxf(hoo,-ell(sub(h,v(0,-.02f,.27f)),v(.23f,.29f,.35f)));U(hoo*.8f,BEARD);U(cap(h,v(0,.34f,-.12f),v(0,.44f,-.40f),.14f,.05f),BEARD);f be2=fmaxf(fabsf((hypotf(b.x,b.z*1.12f)-.325f))-.03f,fabsf(b.y-.52f)-.035f);U(be2,DARK);U(cap(b,v(.12f,.52f,.30f),v(.14f,.18f,.36f),.03f,.03f),DARK);}
  if(k==9){f ha=ell(sub(h,v(0,.10f,-.04f)),v(.345f,.33f,.34f));ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.30f,-.05f,-.02f),v(s*.50f,-.42f,.04f),.095f,.055f)-.015f*sinf(h.y*40),HAIR);}
  if(k==10){f ha=ell(sub(h,v(0,.08f,-.05f)),v(.345f,.36f,.34f));ha=fmaxf(ha,-ell(sub(h,v(0,-.06f,.26f)),v(.24f,.29f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.28f,-.05f,.06f),v(s*.26f,-.66f,.22f),.08f,.055f)-.015f*sinf(h.y*40),HAIR);{V c=sub(h,v(0,.32f,0));f rr=hypotf(c.x,c.z),a=atan2f(c.x,c.z);f k3=fmaxf(fabsf(rr-.25f)-.028f,fabsf(c.y-.02f-.05f*cosf(a*6))-.07f-.05f*cosf(a*6));U(k3*.7f,METAL);}f sk=(hypotf(b.x,b.z*1.05f)-mix(.56f,.24f,ss(.02f,.80f,b.y)))*.7f;sk=fmaxf(sk,fmaxf(b.y-.86f,.02f-b.y));if(sk<d){d=sk;id=PAT;}}
  if(k==11){f ha=ell(sub(h,v(0,.12f,-.06f)),v(.33f,.31f,.33f))-.02f*sinf(h.x*22)*sinf(h.z*22);ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.8f,HAIR);f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.25f-.02f*sinf(h.x*30))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.34f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);}
  if(k==15){f ha=ell(sub(h,v(0,.04f,-.06f)),v(.34f,.36f,.33f));ha=fmaxf(ha,-ell(sub(h,v(0,-.06f,.26f)),v(.24f,.29f,.32f)));U(ha*.8f,HAIR);U(cylY(sub(h,v(0,.23f,0)),.50f,.022f),SNOW);U(ell(sub(h,v(0,.30f,-.02f)),v(.28f,.17f,.28f)),SNOW);U(fmaxf(fabsf(hypotf(h.x,h.z+.02f)-.285f)-.02f,fabsf(h.y-.27f)-.035f),DARK);U(ell(sub(h,v(.26f,.34f,.06f)),v(.11f,.10f,.11f)),DARK);
   f sk=(hypotf(b.x,b.z*1.05f)-mix(.54f,.22f,ss(.02f,.78f,b.y))-.015f*sinf(a0*12))*.7f;sk=fmaxf(sk,fmaxf(b.y-.84f,.02f-b.y));U(sk,DARK);U(fmaxf(hypotf(hypotf(b.x,b.z)-.22f,b.y-.95f)-.09f,-9),SNOW);}
  if(k==16){U(ell(sub(h,v(0,.18f,-.02f)),v(.36f,.20f,.36f)),DARK);U(box(sub(h,v(0,.12f,.30f)),v(.21f,.025f,.13f),.02f),DARK);f be=(hypotf(h.x,(h.z-.10f)*1.1f)-.24f-.02f*sinf(h.x*30))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.36f));be=fmaxf(be,-h.z);U(be,BEARD);U(cap(b,v(.46f,.05f,.16f),v(.52f,2.25f,.16f),.028f,.024f),WOOD);U(box(sub(b,v(.52f,2.36f,.16f)),v(.09f,.12f,.09f),.02f),DARK);U(ell(sub(b,v(.52f,2.36f,.22f)),v(.05f,.08f,.05f)),SNOW);}
  if(k==17){U(ell(sub(h,v(0,.16f,0)),v(.33f,.28f,.33f)),METAL);U(cylY(sub(h,v(0,.12f,0)),.47f-.10f*(h.y-.12f),.03f),METAL);U(cap(h,v(-.2f,-.18f,.24f),v(.2f,-.18f,.24f),.045f,.045f),HAIR);f cp=(hypotf(b.x,b.z*1.1f)-mix(.50f,.27f,ss(.15f,.98f,b.y))-.02f*sinf(a0*9))*.7f;cp=fmaxf(cp,fmaxf(b.y-.99f,.15f-b.y));cp=fmaxf(cp,-(.16f-fabsf(b.x)+(b.z<0?-1:0)));U(cp,CLOTH);for(int i=0;i<3;i++)U(cap(b,v(.06f*(i-1),.52f,.36f),v(.09f*(i-1),.34f,.40f),.022f,.022f),METAL);U(fmaxf(fabsf(hypotf(b.x,b.y-.56f)-.07f)-.018f,fabsf(b.z-.37f)-.03f),METAL);}
  if(k==18){f ha=ell(sub(h,v(0,.06f,-.06f)),v(.32f,.34f,.32f));ha=fmaxf(ha,-ell(sub(h,v(0,-.04f,.26f)),v(.25f,.30f,.32f)));U(ha*.8f,HAIR);U(cylY(sub(h,v(0,.42f,-.01f)),.24f,.21f),DARK);U(cylY(sub(h,v(0,.23f,-.01f)),.39f,.02f),DARK);U(fmaxf(fabsf(hypotf(h.x,h.z+.01f)-.25f)-.012f,fabsf(h.y-.29f)-.035f),SNOW);for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.02f,-.12f,.30f),v(s*.18f,-.10f,.25f),.045f,.022f),HAIR);U(fmaxf(bd-.02f,fmaxf(fabsf(b.x)-.09f,-b.z)),SNOW);}
  if(k==19){f ha=ell(sub(h,v(0,.10f,-.04f)),v(.345f,.33f,.34f));ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2){U(len(sub(h,v(s*.36f,.20f,-.05f)))-.15f,HAIR);U(ell(sub(h,v(s*.30f,.30f,.02f)),v(.12f,.05f,.05f)),SNOW);}f sk=(hypotf(b.x,b.z*1.05f)-mix(.50f,.22f,ss(.10f,.80f,b.y))-.02f*sinf(a0*10))*.7f;sk=fmaxf(sk,fmaxf(b.y-.84f,.16f-b.y));if(sk<d){d=sk;id=PAT;GK=1;GU=a0*2.6f;GV=b.y*5;}}
  if(k==21){U(ell(sub(h,v(0,.20f,-.03f)),v(.37f,.26f,.36f))-.02f*sinf(h.x*24)*sinf(h.z*24+h.y*18),HAIR);U(box(sub(h,v(0,.17f,.31f)),v(.17f,.09f,.03f),.03f),HAIR);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.31f,-.06f,.02f)),v(.09f,.22f,.14f)),HAIR);U(fmaxf(hypotf(h.x,h.y-.20f)-.06f,fabsf(h.z-.35f)-.03f),METAL);
   for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.02f,-.11f,.31f),v(s*.20f,-.30f,.24f),.055f,.03f),BEARD);f cp=(hypotf(b.x,b.z*1.1f)-mix(.52f,.27f,ss(.10f,.98f,b.y))-.02f*sinf(a0*8))*.7f;cp=fmaxf(cp,fmaxf(b.y-.99f,.10f-b.y));U(cp,CLOTH);U(fmaxf(hypotf(hypotf(b.x,b.z)-.25f,b.y-.95f)-.085f,-9),BEARD);U(cap(b,v(.10f,.95f,.30f),v(.02f,.20f,.46f),.035f,.035f),SNOW);
   U(cap(b,v(.48f,.02f,.16f),v(.52f,2.30f,.16f),.030f,.026f),WOOD);U(fmaxf(box(sub(b,v(.70f,2.06f,.16f)),v(.18f,.18f,.02f),0),.10f*sinf(b.y*22)+b.x-.86f),SNOW);}
  if(k==12){f ha=ell(sub(h,v(0,.08f,-.05f)),v(.335f,.33f,.33f));ha=fmaxf(ha,-ell(sub(h,v(0,-.10f,.26f)),v(.25f,.26f,.32f)));U(ha*.8f,HAIR);
   U(cylY(sub(h,v(0,.36f,-.02f)),.27f,.20f)-.01f,DARK);U(fmaxf(fabsf(hypotf(h.x,h.z+.02f)-.285f)-.022f,fabsf(h.y-.22f)-.045f),SNOW);U(box(sub(h,v(0,.17f,.27f)),v(.20f,.02f,.11f),.02f),DARK);U(ell(sub(h,v(0,.66f,.16f)),v(.075f,.19f,.075f)),SNOW);
   for(int s=-1;s<=1;s+=2)U(cap(b,v(s*.22f,.92f,.20f),v(-s*.16f,.50f,.30f),.040f,.040f),SNOW);
   {V c=sub(b,v(.04f,.40f,.46f));c=rx(c,.50f);U(cylY(c,.27f,.15f),SKIN);for(int s=-1;s<=1;s+=2)U(cylY(sub(c,v(0,s*.15f,0)),.288f,.022f),DARK);U(cylY(sub(c,v(0,.165f,0)),.245f,.02f),SNOW);f a=atan2f(c.x,c.z)*4/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.278f,.14f),fabsf(fabsf(a)-.25f-c.y*.9f)*.2f-.012f),DARK);}}
  if(k==13){f ha=ell(sub(h,v(0,.10f,-.05f)),v(.345f,.33f,.34f))-.03f*sinf(h.x*17+h.z*9);ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.75f,HAIR);f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.245f)*.7f;be=fmaxf(be,fmaxf(h.y+.15f,-h.y-.33f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);
   U(fmaxf(hypotf(hypotf(b.x,b.z*1.05f)-.23f,(b.y-.97f)*.9f)-.085f,-9),SNOW);U(cap(b,v(.12f,.95f,.24f),v(.16f,.55f,.34f),.07f,.06f),SNOW);U(cap(b,v(-.28f,.95f,.12f),v(.30f,.42f,.26f),.035f,.035f),DARK);U(box(sub(b,v(.40f,.40f,.05f)),v(.13f,.15f,.16f),.05f),WOOD);}
  if(k==14){U(ell(sub(h,v(0,.20f,-.02f)),v(.41f,.24f,.40f))-.02f*sinf(h.x*26)*sinf(h.z*26+h.y*20),HAIR);U(ell(sub(h,v(0,.36f,-.02f)),v(.30f,.20f,.30f)),SNOW);f be=(hypotf(h.x,(h.z-.12f)*1.1f)-mix(.14f,.31f,ss(-.75f,-.10f,h.y))-.025f*sinf(h.x*30))*.65f;be=fmaxf(be,fmaxf(h.y+.09f,-h.y-.78f));be=fmaxf(be,-h.z-.02f);U(be,BEARD);U(ell(sub(h,v(0,-.05f,.32f)),v(.075f,.075f,.08f)),SKIN);
   {V c=sub(b,v(-.52f,.55f,.14f));c=rz(c,.10f);U(cap(c,v(0,-.45f,0),v(0,.60f,0),.035f,.035f),WOOD);U(box(sub(c,v(-.10f,.56f,0)),v(.15f,.11f,.035f),.02f),METAL);}}
  if(k==7){U(ell(sub(h,v(0,.17f,-.03f)),v(.34f,.20f,.33f)),BEARD);U(box(sub(h,v(0,.13f,.28f)),v(.20f,.03f,.12f),.02f),HAIR);U(cap(v(fabsf(h.x),h.y,h.z),v(.02f,-.10f,.30f),v(.17f,-.22f,.24f),.05f,.03f),HAIR);f ap=bd-.03f;ap=fmaxf(ap,fmaxf(fabsf(b.x)-.24f,-b.z));U(ap,APRON);}
  if(k==6){U(cylY(sub(h,v(0,.14f,0)),.46f,.025f),STRIPE);U(ell(sub(h,v(0,.18f,0)),v(.28f,.22f,.28f)),STRIPE);f be=(hypotf(h.x,(h.z-.10f)*1.1f)-mix(.12f,.24f,ss(-.5f,-.1f,h.y)))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.5f));U(be,BEARD);U(cap(b,v(.40f,.40f,.15f),v(.78f,1.25f,.55f),.022f,.012f),WOOD);}}
 if(d*sc<WD){WD=d*sc;WH=k;} *o=id;return d*sc;}
static f dog(V p,int*o){f d=1e9;int id=0;f sit=DIR==9;f ph=T;f lg=FRM>=0&&!sit?.13f:0;
 U(ell(sub(p,v(0,sit?.36f:.42f,sit?-.08f:0)),v(.17f,sit?.30f:.17f,sit?.22f:.36f)),HAIR);V h=sub(p,v(0,.70f,.32f));U(ell(h,v(.17f,.16f,.18f)),HAIR);U(cap(h,v(0,-.04f,.1f),v(0,-.05f,.30f),.09f,.055f),SKIN);U(len(sub(h,v(0,-.02f,.35f)))-.04f,HOLE);
 for(int s=-1;s<=1;s+=2){U(cap(h,v(s*.10f,.10f,-.02f),v(s*.17f,.27f,-.05f),.06f,.03f),HAIR);U(len(sub(h,v(s*.08f,.05f,.155f)))-.03f,SNOW);for(int q=-1;q<=1;q+=2){f a=lg*sinf(ph+(s*q>0?0:3.14f));U(cap(p,v(s*.10f,.34f,q*.22f),v(s*.10f,.05f,q*.22f+a+(sit?.1f:0)),.055f,.055f),HAIR);}}
 U(cap(p,v(0,.45f,-.32f),v(.12f*sinf(ph*2),.68f,-.50f),.05f,.035f),HAIR);*o=id;return d;}
/* ---- дома и вещи ---- */
static f hs(V p,f w,f h,f dp,f rh,int*o,int door,f dx){ f d=1e9;int id=0; // центр переднего края в z=0, дом уходит назад
 V c=sub(p,v(0,0,-dp));U(box(sub(c,v(0,h*.5f,0)),v(w,h*.5f,dp),.02f),WALL);V r=v(c.z,c.y,c.x);f k=rh/dp;f rf=roof(r,dp+.16f,h-.02f,w+.25f,rh);rf-=.035f*(((c.y*5)-floorf(c.y*5)))+.02f*sinf(c.x*9+3*floorf(c.y*5));U(rf*.7f,ROOF);(void)k;
 {V q=sub(p,v(dx,.62f,.0f));U(box(q,v(.42f,.64f,.05f),.02f),door);f fr=box(q,v(.50f,.72f,.07f),.02f);fr=fmaxf(fr,-box(q,v(.40f,.62f,.3f),.0f));U(fr,WOOD);U(box(sub(p,v(dx,.04f,.25f)),v(.55f,.07f,.22f),.02f),STONE);U(len(sub(p,v(dx+.27f,.60f,.08f)))-.045f,DARK);}
 *o=id;return d;}
static f win(V p,f x,f y,int*id,f d){V q=sub(p,v(x,y,0));f a=box(q,v(.30f,.30f,.03f),0);if(a<d){d=a;*id=GLASS;}f b=box(q,v(.37f,.37f,.05f),.01f);b=fmaxf(b,-fmaxf(fabsf(fabsf(q.x)-.15f)-.115f,fabsf(fabsf(q.y)-.15f)-.115f));if(b<d){d=b;*id=WOOD;}return d;}
static f bark(V p,V a,V b,f r0,f r1){return cap(p,a,b,r0,r1)-.02f*sinf(p.y*9+atan2f(p.x,p.z)*5);}

static f sack(V p,f s,f lean){V c=mul(p,1/s);c=rz(c,lean);f k=ell(sub(c,v(0,.40f,0)),v(.36f,.46f,.30f));k=smin(k,box(sub(c,v(0,.18f,0)),v(.30f,.16f,.24f),.10f),.12f);k=smin(k,cap(c,v(0,.80f,0),v(0,.92f,0),.09f,.16f),.05f);k-=.012f*sinf(atan2f(c.x,c.z)*9+c.y*4);return k*.8f*s;}
static f tie(V p,f s,f lean){V c=mul(p,1/s);c=rz(c,lean);return fmaxf(fabsf(hypotf(c.x,c.z)-.115f)-.03f,fabsf(c.y-.80f)-.035f)*s;}
static f wingd(V p,f ph,int*o){f d=1e9;int id=0;V c=sub(p,v(0,4.55f,2.15f));
 for(int i=0;i<4;i++){V q=rz(c,ph+i*1.5708f);U(cap(q,v(0,0,0),v(0,3.7f,0),.09f,.05f),WOOD);V e=sub(q,v(.42f,2.25f,-.02f));f fr=fmaxf(box(e,v(.40f,1.35f,.03f),0),-fmaxf(fabsf(e.x-(roundf(e.x/.27f)*.27f))*-1+.105f,fabsf(e.y-(roundf(e.y/.33f)*.33f))*-1+.13f)*1.f);f gx=fabsf(e.x-(floorf(e.x/.27f)+.5f)*.27f),gy=fabsf(e.y-(floorf(e.y/.34f)+.5f)*.34f);f bars=fminf(.135f-gx,.17f-gy)-.035f;(void)fr;U(fmaxf(box(e,v(.40f,1.35f,.03f),0),bars),DARK);if(i&1||1){V k=sub(q,v(.42f,1.75f,-.05f));U(box(k,v(.36f,.80f,.012f),0)+(h2(i,3)>.5f?0:.4f*ss(1.2f,2.2f,q.y)),SNOW);}}
 U(cap(c,v(0,0,-.7f),v(0,0,.12f),.16f,.15f),WOOD);*o=id;return d;}
static f millb(V p,int*o){f d=1e9;int id=0;
 {f r=hypotf(p.x,p.z);f k=(r-mix(2.35f,2.15f,cl(p.y/1.5f,0,1)))*.9f;k=fmaxf(k,p.y-1.5f);U(k,STONE);}
 {f a=atan2f(p.x,p.z);f s=.7854f;f b=a-roundf(a/s)*s;f r=hypotf(p.x,p.z)*cosf(b);f k=(r-mix(2.02f,1.42f,cl((p.y-1.5f)/3.4f,0,1)))*.8f;k=fmaxf(k,fmaxf(p.y-4.9f,1.45f-p.y));if(k<d){d=k;id=WALL;}U(cylY(sub(p,v(0,1.55f,0)),2.28f,.07f),WOOD);}
 {V c=sub(p,v(0,4.85f,0));f co=(hypotf(c.x,c.z*.92f)*.95f+c.y-1.85f)*.62f;co=fmaxf(co,-c.y);co-=.03f*(((p.y*5)-floorf(p.y*5)));U(co*.8f,ROOF);}
 {V q=sub(p,v(-.15f,.75f,2.24f));U(box(q,v(.46f,.72f,.07f),.02f),DOOR);f fr=box(q,v(.56f,.82f,.10f),.02f);fr=fmaxf(fr,-box(q,v(.44f,.70f,.4f),0));U(fr,WOOD);U(box(sub(p,v(-.15f,.05f,2.6f)),v(.7f,.08f,.3f),.02f),STONE);}
 {V q=sub(p,v(.0f,3.1f,1.70f));U(box(q,v(.24f,.28f,.06f),0),GLASS);f b=box(q,v(.31f,.35f,.09f),.01f);b=fmaxf(b,-fmaxf(fabsf(fabsf(q.x)-.12f)-.09f,fabsf(fabsf(q.y)-.14f)-.105f));U(b,WOOD);}
 *o=id;return d;}
static f board(V p,f w,f h,int*o){f d=1e9;int id=0;U(box(p,v(w,h,.04f),.02f),BEARD);f fr=fmaxf(box(p,v(w+.05f,h+.05f,.065f),.02f),-box(p,v(w-.05f,h-.05f,.3f),0));U(fr,WOOD);*o=id;return d;}

static f bellf(V c,int*o){f d=1e9;int id=0;f y=c.y;f rr=y>.0f?mix(.44f,.20f,ss(.0f,.62f,y)):mix(.44f,.66f,ss(.0f,-.42f,y));f k=(hypotf(c.x,c.z)-rr)*.75f;k=fmaxf(k,fmaxf(y-.62f,-y-.42f));f in=(hypotf(c.x,c.z)-rr+.07f)*.75f;k=fmaxf(k,-fmaxf(in,y-.50f));k-=.02f*ss(.05f,.0f,fabsf(y+.34f))+.015f*ss(.04f,0,fabsf(y-.30f));U(k,METAL);U(fmaxf(in+.03f,fmaxf(y-.45f,-y-.38f)),HOLE);U(fmaxf(fabsf(hypotf(c.x,y-.72f)-.10f)-.035f,fabsf(c.z)-.05f),METAL);*o=id;return d;}
static f churchb(V p,int*o){f d=1e9;int id=0;
 {V c=sub(p,v(0,0,-2.2f));f top=4.6f-1.5f*jag(c.x*.6f,3)-1.9f*ss(1.2f,3.3f,c.x)-1.1f*ss(-2.2f,-3.7f,c.x);f k=box(sub(c,v(0,2.4f,0)),v(3.6f,2.6f,.34f),.02f);k=fmaxf(k,(c.y-top)*.55f);
  f hw=.72f;f op=c.y<1.55f?fabsf(c.x)-hw:fmaxf(hypotf(c.x-.45f,c.y-1.55f),hypotf(c.x+.45f,c.y-1.55f))-1.17f;k=fmaxf(k,-op);
  f ro=hypotf(c.x,c.y-3.35f)-.55f;k=fmaxf(k,-ro);for(int s=-1;s<=1;s+=2){f w=c.y<2.0f?fmaxf(fabsf(c.x-s*2.1f)-.26f,1.0f-c.y):hypotf(c.x-s*2.1f,c.y-2.0f)-.26f;k=fmaxf(k,-w);}
  k=fminf(k,fmaxf(fmaxf(fabsf(op)-.10f,fabsf(c.z)-.44f),(c.y-top)*.55f));f rs=fminf(fabsf(ro)-.07f,fmaxf(ro,.045f-0*c.y+fminf(fminf(fabsf(c.x),fabsf(c.y-3.35f)),fabsf(fabsf(c.x)-fabsf(c.y-3.35f))*.7f)-.09f));k=fminf(k,fmaxf(fmaxf(rs,fabsf(c.z)-.16f),(c.y-top)*.55f));U(k*.7f,STONE);}
 for(int s=-1;s<=1;s+=2){V c=sub(p,v(s*3.45f,0,-.2f));f top=(s<0?2.1f:1.2f)-1.1f*jag(c.z*.8f,7+s)-.5f*ss(.4f,1.9f,c.z);f k=box(sub(c,v(0,1.2f,0)),v(.28f,1.4f,2.0f),.02f);k=fmaxf(k,(c.y-top)*.55f);f w=fmaxf(fmaxf(fabsf(c.z+.2f)-.25f,.55f-c.y),c.y-1.6f);if(s<0)k=fmaxf(k,-w);U(k*.7f,STONE);}
 for(int i=0;i<4;i++){static const f X[]={-2.1f,2.1f,-2.1f,2.1f},Z[]={-.9f,-.7f,.9f,1.1f},H[]={2.1f,.8f,.55f,1.35f};V c=sub(p,v(X[i],0,Z[i]));f a=atan2f(c.x,c.z);f k=hypotf(c.x,c.z)-.26f+.02f*cosf(a*8);k=fmaxf(k,(c.y-H[i]-.18f*sinf(a*2+i))*.6f);k=fminf(k,box(sub(c,v(0,.08f,0)),v(.36f,.12f,.36f),.03f));U(k*.8f,STONE);}
 {V c=sub(p,v(2.6f,.2f,1.5f));c=rz(c,1.45f);c=ry(c,.6f);U((fmaxf(hypotf(c.x,c.z)-.24f,fabsf(c.y)-.55f))*.8f,STONE);}
 *o=id;return d;}
static f vatb(V p,f R,f H,int lit,int*o){f d=1e9;int id=0;f a=atan2f(p.x,p.z);f rr=R*(.90f+.10f*sinf(p.y/H*2.6f+.3f));f q=a*9/3.14159f;q-=roundf(q);f k=(hypotf(p.x,p.z)-rr)+.012f*ss(.10f,.03f,fabsf(q));k=fmaxf(k,fmaxf(p.y-H,-p.y));k=fmaxf(k,-fmaxf(hypotf(p.x,p.z)-rr+.07f,H-.22f-p.y));U(k*.8f,WOOD);
 for(int i=0;i<3;i++)U(fmaxf(fabsf(hypotf(p.x,p.z)-rr)-.022f,fabsf(p.y-H*(.16f+.33f*i))-.035f),METAL);
 U(cylY(sub(p,v(0,H-.16f,0)),rr-.08f,.05f),lit?LIT:HOLE);*o=id;return d;}
static f ringf(V c,f R){f k=1e9;for(int i=0;i<7;i++){f a=i*6.28318f/7;if(i==0)continue;f x=sinf(a)*R,y=cosf(a)*R;V q=sub(c,v(x,y,0));q=rz(q,-0*a);f b=hypotf(q.x,q.y-.07f)-.045f;b=fminf(b,fmaxf(fabsf(q.x)-.035f-.05f*ss(.04f,-.11f,q.y),fabsf(q.y+.04f)-.07f));for(int s=-1;s<=1;s+=2){if(i==1&&s<0||i==6&&s>0)continue;f a2=a+s*3.14159f/7;V e=v(sinf(a2)*R,cosf(a2)*R-.015f,0),st=v(x,y-.0f,0);b=fminf(b,cap(v(c.x,c.y,0),st,e,.018f,.018f));}k=fminf(k,b);}return k;}
static f thing(V p,int k,int*o){ f d=1e9;int id=0,m;
 switch(k){
 case 0:{f a=hs(p,2.35f,1.45f,1.35f,1.7f,&m,DOOR,-.2f);U(a,m);d=win(p,-1.55f,.80f,&id,d);d=win(p,1.35f,.80f,&id,d);V c=sub(p,v(1.55f,2.9f,-1.6f));U(box(c,v(.24f,.75f,.24f),.02f)-.02f*(sinf(p.y*16)>0),STONE);U(box(sub(p,v(1.55f,3.65f,-1.6f)),v(.31f,.07f,.31f),.02f),STONE);for(int i=0;i<4;i++)U(cap(p,v(.75f+i*.17f,1.36f,.12f),v(.75f+i*.17f,1.02f,.14f),.05f,.075f),LEAF);break;}
 case 1:{f a=hs(p,2.6f,1.6f,1.4f,1.5f,&m,DOORM,-.7f);U(a,m);d=win(p,.75f,.85f,&id,d);d=win(p,1.75f,.85f,&id,d);U(box(sub(p,v(1.25f,.42f,.22f)),v(.95f,.05f,.2f),.02f),WOOD);for(int i=0;i<4;i++)U(ell(sub(p,v(.62f+i*.42f,.55f,.24f)),v(.17f,.11f,.13f)),BEARD);U(box(sub(p,v(-1.75f,2.9f,-1.3f)),v(.33f,.9f,.33f),.02f)-.02f*(sinf(p.y*16)>0),STONE);U(box(sub(p,v(-1.75f,3.8f,-1.3f)),v(.41f,.08f,.41f),.02f),STONE);break;}
 case 2:{f a=hs(p,1.9f,1.35f,1.2f,1.45f,&m,DOOR,.55f);U(a,m);d=win(p,-.85f,.78f,&id,d);U(box(sub(p,v(-1.1f,2.6f,-1.3f)),v(.20f,.6f,.20f),.02f),STONE);for(int i=0;i<3;i++)U(ell(sub(p,v(-1.1f+i*.25f,.40f,.12f)),v(.10f,.09f,.08f)),LEAF);break;}
 case 3:{for(int s=-1;s<=1;s+=2)for(int q=0;q<2;q++)U(cap(p,v(s*1.95f,0,-q*2.4f),v(s*1.95f,1.75f,-q*2.4f),.10f,.09f),WOOD);U(box(sub(p,v(0,.9f,-2.5f)),v(2.0f,.9f,.1f),.02f),WALL);V c=sub(p,v(0,0,-1.2f));V r=v(c.z,c.y,c.x);f rf=roof(r,1.65f,1.65f,2.3f,1.0f);rf=fmaxf(rf,-(rf+.16f));rf-=.035f*(((c.y*5)-floorf(c.y*5)));U(rf*.6f,ROOF);
  U(box(sub(p,v(-1.1f,.45f,-1.7f)),v(.62f,.5f,.5f),.04f),STONE);U(ell(sub(p,v(-1.1f,.55f,-1.18f)),v(.34f,.24f,.08f)),FLAME);U(box(sub(p,v(.55f,.25f,-.55f)),v(.20f,.27f,.18f),.02f),WOOD);U(box(sub(p,v(.55f,.60f,-.55f)),v(.38f,.09f,.17f),.03f),DARK);U(cap(p,v(.9f,.62f,-.55f),v(1.15f,.64f,-.55f),.09f,.02f),DARK);U(cylY(sub(p,v(1.45f,.28f,-1.5f)),.28f,.28f),WOOD);break;}
 case 4:{f r=hypotf(p.x,p.z);f w=fmaxf(fabsf(r-.62f)-.13f,fabsf(p.y-.30f)-.32f);f a=atan2f(p.x,p.z)*11/6.283f+.5f*((int)floorf(p.y*4)&1);a-=roundf(a);U(w+.02f*ss(.1f,.04f,fabsf(fabsf(a)-.5f)),STONE);U(fmaxf(r-.5f,fabsf(p.y-.2f)-.02f),HOLE);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.66f,.95f,0)),v(.07f,.75f,.07f),.01f),WOOD);U(cap(p,v(-.75f,1.32f,0),v(.75f,1.32f,0),.07f,.07f),WOOD);V q=v(p.z,p.y,p.x);U(roof(q,.55f,1.62f,.95f,.5f)*.8f,ROOF);U(cap(p,v(0,1.3f,0),v(0,.95f,0),.02f,.02f),DARK);U(cylY(sub(p,v(0,.80f,0)),.15f,.14f),WOOD);break;}
 case 5:{f t=bark(p,v(0,-.1f,0),v(.05f,1.9f,0),.52f,.34f);t=smin(t,bark(p,v(0,1.7f,0),v(-1.3f,3.1f,.1f),.28f,.10f),.2f);t=smin(t,bark(p,v(0,1.7f,0),v(1.25f,3.3f,-.1f),.28f,.10f),.2f);t=smin(t,bark(p,v(.05f,1.8f,0),v(.1f,3.9f,-.2f),.26f,.07f),.2f);t=fminf(t,cap(p,v(-1.0f,2.8f,0),v(-2.0f,3.3f,.1f),.10f,.03f));t=fminf(t,cap(p,v(.9f,2.8f,0),v(1.95f,2.95f,.1f),.10f,.03f));t=fminf(t,cap(p,v(-.7f,2.45f,0),v(-.65f,3.9f,-.1f),.09f,.03f));t=fminf(t,cap(p,v(.75f,2.6f,0),v(.70f,4.0f,-.1f),.09f,.03f));for(int s=0;s<4;s++){f a=s*1.571f+.6f;t=smin(t,cap(p,v(cosf(a)*.3f,.15f,sinf(a)*.3f),v(cosf(a)*.85f,-.05f,sinf(a)*.8f),.17f,.05f),.12f);}U(t*.7f,WOOD);
   for(int i=0;i<26;i++){f a=i*2.4f,q=.5f+1.5f*sqrtf(h2(i,4));V c=v(cosf(a)*q,3.05f+1.0f*h2(i,9),sinf(a)*.7f*q);U(ell(sub(p,c),v(.20f,.12f,.17f)),LEAF);}U(ell(sub(p,v(.0f,1.0f,.47f)),v(.26f,.20f,.06f)),BEARD);break;}
 case 6:case 7:{f s=k==6?1:.8f;V c=mul(k==6?p:v(-p.x,p.y,p.z),1/s);f tr=cap(c,v(0,-.1f,0),v(.08f,1.4f,0),.15f,.09f);tr=smin(tr,cap(c,v(.08f,1.3f,0),v(-.25f,2.75f,0),.09f,.025f),.05f);tr=smin(tr,cap(c,v(.06f,1.1f,0),v(.75f,2.2f,-.1f),.08f,.025f),.05f);tr=fminf(tr,cap(c,v(.45f,1.75f,-.05f),v(.42f,2.5f,0),.05f,.02f));tr=fminf(tr,cap(c,v(-.05f,1.9f,0),v(-.75f,2.35f,.1f),.05f,.02f));U(tr*s,DARK);break;}
 case 8:{for(int i=0;i<2;i++)U(cap(p,v(-.35f+i*.7f,0,0),v(-.35f+i*.7f+.03f,.62f+.08f*i,0),.075f,.06f),WOOD);U(box(sub(p,v(0,.42f,.05f)),v(.62f,.055f,.03f),.01f),WOOD);U(box(sub(p,v(0,.22f,.05f)),v(.62f,.05f,.03f),.01f),WOOD);break;}
 case 9:{U(fmaxf(cylY(sub(p,v(0,.24f,0)),.19f+.05f*(p.y-.2f)*2,.24f),-cylY(sub(p,v(0,.32f,0)),.17f,.24f))*.8f,WOOD);U(fmaxf(fabsf(hypotf(p.x,p.z)-.215f)-.015f,fabsf(p.y-.30f)-.035f),DARK);f r=fabsf(hypotf(p.x,(p.y-.48f))-.19f);U(fmaxf(hypotf(r,p.z)-.016f,.46f-p.y),DARK);break;}
 case 10:{f y=p.y-.42f;U(cylY(sub(p,v(0,.42f,0)),.33f-.22f*y*y,.40f)*.8f+.008f*sinf(atan2f(p.x,p.z)*12),WOOD);for(int s=-1;s<=1;s+=2)U(fmaxf(fabsf(hypotf(p.x,p.z)-(.345f-.22f*y*y))-.015f,fabsf(y-s*.22f)-.035f),DARK);break;}
 case 11:case 12:{f s=k==11?1:.62f;V c=mul(p,1/s);f g=box(sub(c,v(0,.38f,0)),v(.30f,.52f,.11f),.05f);g=fmaxf(g,hypotf(c.x,fmaxf(c.y-.55f,0))-.31f);U(g*s,STONE);if(k==12){U(fmaxf(fabsf(hypotf(c.x,(c.y-.45f)*1.1f)-.13f)-.03f,fabsf(c.z-.11f)-.03f)*s,HOLE);}U(ell(sub(c,v(0,-.05f,.1f)),v(.45f,.12f,.25f))*s,SNOW);break;}
 case 13:{U(box(sub(p,v(0,.40f,0)),v(.95f,.06f,.24f),.02f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.70f,.18f,0)),v(.09f,.2f,.18f),.02f),WOOD);break;}
 case 14:{V c=sub(p,v(0,0,-.35f));U(fmaxf(box(sub(c,v(0,.3f,0)),v(.42f,.32f,.40f),.02f),-(hypotf(p.x,fmaxf(p.y-.28f,0))-.20f+(p.z<-.4f?1:0))),WOOD);U(fmaxf(hypotf(p.x,fmaxf(p.y-.28f,0))-.20f,fabsf(p.z+.02f)-.02f),HOLE);U(roof(c,.52f,.58f,.50f,.38f)*.8f,ROOF);break;}
 case 15:{f r=hypotf(p.x,p.z);U(fmaxf(fmaxf(r-.26f,fabsf(p.y-.08f)-.10f),-(fmaxf(r-.19f,.06f-p.y))),STONE);break;}
 case 16:{f h=(hypotf(p.x,p.z)-mix(.95f,.12f,ss(-.2f,1.35f,p.y))-.05f*sinf(atan2f(p.x,p.z)*14+p.y*5))*.6f;h=fmaxf(h,fmaxf(p.y-1.3f,-p.y));U(h,BEARD);U(cap(p,v(.0f,.9f,0),v(.0f,1.75f,0),.04f,.03f),WOOD);break;}
 case 17:{U(box(sub(p,v(0,.62f,0)),v(.9f,.10f,.5f),.02f),WOOD);for(int s=-1;s<=1;s+=2){V w=sub(p,v(s*.55f,.40f,.52f));f r=hypotf(w.x,w.y);U(fmaxf(fabsf(r-.36f)-.05f,fabsf(w.z)-.05f),DARK);f a=atan2f(w.x,w.y)*1.0f;f q=fabsf(sinf(a*2))*r;U(fmaxf(fmaxf(q-.03f,r-.36f),fabsf(w.z)-.03f),WOOD);}U(cap(p,v(.8f,.62f,.3f),v(1.7f,.12f,.45f),.05f,.045f),WOOD);U(ell(sub(p,v(-.2f,.80f,0)),v(.55f,.24f,.38f))-.03f*sinf(p.x*20),BEARD);break;}
 case 18:{U(cap(p,v(0,0,0),v(0,1.35f,0),.08f,.07f),WOOD);U(box(sub(p,v(.1f,1.15f,.09f)),v(.62f,.17f,.04f),.02f),BEARD);break;}
 case 19:{for(int i=0;i<5;i++)U(ell(sub(p,v((h2(i,1)-.5f)*1.0f,.10f+.10f*h2(i,2),(h2(i,3)-.5f)*.5f)),v(.26f,.20f+.1f*h2(i,7),.22f)),STONE);break;}
 // --- изба
 case 30:{U(box(sub(p,v(0,.28f,-1.05f)),v(.62f,.18f,1.05f),.04f),WOOD);U(box(sub(p,v(0,.48f,-.95f)),v(.55f,.10f,.95f),.08f),SNOW);f bl=box(sub(p,v(0,.52f,-.62f)),v(.60f,.12f,.65f),.08f);if(bl<d){d=bl;id=PAT;GK=2;GU=p.x*3.2f;GV=p.z*3.2f;}U(ell(sub(p,v(0,.64f,-1.70f)),v(.40f,.13f,.22f)),SNOW);U(box(sub(p,v(0,.62f,-2.08f)),v(.66f,.5f,.06f),.03f),WOOD);break;}
 case 31:{U(box(sub(p,v(0,.62f,-.4f)),v(.95f,.07f,.48f),.02f),WOOD);for(int s=-1;s<=1;s+=2)for(int q=0;q<2;q++)U(box(sub(p,v(s*.78f,.28f,-.08f-q*.66f)),v(.07f,.3f,.07f),.01f),WOOD);U(fmaxf(len(sub(p,v(-.35f,.83f,-.35f)))-.17f,-(len(sub(p,v(-.35f,.92f,-.35f)))-.15f)),STONE);U(cylY(sub(p,v(.35f,.80f,-.45f)),.05f,.12f),SNOW);U(ell(sub(p,v(.35f,1.01f,-.45f)),v(.045f,.10f,.045f)),LIT);U(box(sub(p,v(.05f,.71f,-.2f)),v(.16f,.02f,.11f),.0f),SNOW);break;}
 case 32:{U(box(sub(p,v(0,.75f,-.75f)),v(1.05f,.78f,.75f),.05f)+.02f*ss(.06f,.02f,fabsf(p.y*2.2f-roundf(p.y*2.2f))),STONE);U(fmaxf(hypotf(p.x,fmaxf(p.y-.42f,0))-.38f,fabsf(p.z)-.03f),HOLE);U(ell(sub(p,v(0,.24f,.02f)),v(.26f,.17f,.06f)),FLAME);U(box(sub(p,v(.35f,2.1f,-1.1f)),v(.32f,1.0f,.32f),.03f),STONE);U(cylY(sub(p,v(-.45f,1.68f,-.6f)),.21f,.15f),DARK);break;}
 case 33:{for(int i=0;i<3;i++)U(box(sub(p,v(0,.35f+i*.55f,-.15f)),v(1.0f,.04f,.17f),.01f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*1.0f,.85f,-.15f)),v(.05f,.9f,.18f),.01f),WOOD);for(int r=0;r<3;r++)for(int i=0;i<5;i++){f x=-.76f+i*.38f;U(cylY(sub(p,v(x,.53f+r*.55f,-.12f)),.115f,.13f),(i+r)%3==0?DARK:SNOW);U(cylY(sub(p,v(x,.68f+r*.55f,-.12f)),.085f,.025f),WOOD);}break;}
 case 34:{U(box(sub(p,v(0,.85f,-.12f)),v(.50f,.85f,.07f),.04f),WOOD);f cl2=box(sub(p,v(0,.98f,.0f)),v(.53f,.70f,.07f),.05f)-.03f*sinf(p.x*17);U(cl2*.7f,SNOW);break;}
 case 35:{U(box(sub(p,v(0,.85f,-.12f)),v(.50f,.85f,.07f),.04f),WOOD);U(box(sub(p,v(0,.90f,-.03f)),v(.38f,.66f,.02f),.02f),GLASS);U(ell(sub(p,v(.55f,.10f,.05f)),v(.4f,.14f,.2f))-.02f*sinf(p.x*20),SNOW);break;}
 case 36:{U(box(sub(p,v(0,.03f,-.5f)),v(.62f,.05f,.5f),.02f),WOOD);U(fmaxf(fabsf(hypotf(p.x,p.z+.25f)-.11f)-.025f,fabsf(p.y-.09f)-.03f),DARK);break;}
 case 37:{U(box(sub(p,v(0,.32f,-.35f)),v(.62f,.30f,.35f),.03f),WOOD);U(box(sub(p,v(0,.66f,-.35f)),v(.65f,.07f,.38f),.05f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.42f,.38f,-.35f)),v(.05f,.38f,.39f),.02f),DARK);break;}
 case 38:{U(cylY(sub(p,v(0,.36f,0)),.25f,.04f),WOOD);for(int i=0;i<3;i++){f a=i*2.094f;U(cap(p,v(cosf(a)*.15f,.35f,sinf(a)*.15f),v(cosf(a)*.22f,0,sinf(a)*.22f),.04f,.035f),WOOD);}break;}

 case 40:{f a=millb(p,&m);U(a,m);break;}
 case 41:case 42:case 43:case 44:case 45:case 46:case 47:case 48:{f a=wingd(p,(k-41)*.19635f,&m);U(a,m);break;}
 case 49:{for(int i=0;i<5;i++){static const f X[]={-1.05f,.15f,1.15f,-.45f,.75f},Z[]={-.75f,-.95f,-.55f,.15f,.25f},R[]={.16f,-.10f,.34f,-.26f,.20f},Y[]={.62f,.80f,.55f,.34f,.36f};V c=sub(p,v(X[i],Y[i],Z[i]));c=rz(c,R[i]);c=rx(c,.30f);U(box(c,v(.50f,.27f,.03f),.01f),SNOW);U(fmaxf(box(c,v(.58f,.35f,.06f),.02f),-box(c,v(.47f,.24f,.3f),0)),DARK);if(i<3)U(cap(c,v(0,-.3f,-.05f),v(0,-1.0f,-.05f),.06f,.06f),DARK);}break;}
 case 50:{V c=sub(p,v(0,.95f,-.2f));c=rx(c,-.55f);f tr=fmaxf(box(c,v(.36f,.20f,.85f),.02f),-box(sub(c,v(0,.12f,0)),v(.28f,.2f,1.2f),0));U(tr,WOOD);for(int s=-1;s<=1;s+=2)U(cap(p,v(s*.32f,0,.35f),v(s*.32f,1.15f,.35f),.06f,.06f),WOOD);U(cap(p,v(.62f,0,.35f),v(.62f,1.75f,.35f),.06f,.05f),WOOD);U(cap(p,v(.62f,1.70f,.35f),v(1.0f,1.70f,.35f),.05f,.04f),WOOD);U(fmaxf((hypotf(p.x-.98f,p.z-.35f)-mix(.20f,.08f,ss(1.25f,1.6f,p.y)))*.8f,fabsf(p.y-1.42f)-.18f),METAL);U(len(sub(p,v(.98f,1.20f,.35f)))-.05f,DARK);break;}
 case 51:{for(int s=-1;s<=1;s+=2)for(int q=0;q<2;q++)U(cap(p,v(s*1.35f,0,-q*1.8f),v(s*1.35f,1.5f+.0f*q,-q*1.8f),.09f,.08f),WOOD);U(box(sub(p,v(0,.8f,-1.9f)),v(1.4f,.8f,.07f),.02f),WALL);U(box(sub(p,v(-1.38f,.7f,-.95f)),v(.06f,.7f,.9f),.02f),WALL);V c=sub(p,v(0,1.55f,-.9f));c=rx(c,.22f);U(box(c,v(1.65f,.07f,1.25f),.02f)-.02f*(((c.z*4)-floorf(c.z*4))),ROOF);U(box(sub(p,v(.62f,.42f,.02f)),v(.66f,.40f,.05f),.02f),DOOR);U(cap(p,v(.0f,.78f,.05f),v(1.3f,.78f,.05f),.05f,.05f),WOOD);U(ell(sub(p,v(-.6f,.12f,-.9f)),v(.7f,.22f,.55f))-.03f*sinf(p.x*20),BEARD);break;}
 case 52:{U(ell(p,v(1.15f,.42f,.75f)),DARK);for(int i=0;i<15;i++){f a=i*2.4f,q=.98f*sqrtf((i+.5f)/15);f x=cosf(a)*q*1.05f,z=sinf(a)*q*.72f;V c=sub(p,v(x,.10f+.40f*sqrtf(fmaxf(0,1-q*q)),z));c=ry(c,h2(i,7)*6);c=rx(c,.5f*(h2(i,8)-.2f));U(box(c,v(.23f,.02f,.16f),0),SNOW);U(len(sub(c,v(0,.03f,0)))-.04f,HOLE);}break;}
 case 53:{f a=sack(sub(p,v(-.45f,0,-.1f)),1.05f,.08f);a=fminf(a,sack(sub(p,v(.42f,0,-.05f)),1.0f,-.10f));a=fminf(a,sack(sub(p,v(.0f,.0f,.42f)),.82f,.25f));U(a,BEARD);U(fminf(tie(sub(p,v(-.45f,0,-.1f)),1.05f,.08f),fminf(tie(sub(p,v(.42f,0,-.05f)),1.0f,-.10f),tie(sub(p,v(0,0,.42f)),.82f,.25f))),DARK);break;}
 case 54:{U(box(sub(p,v(0,.50f,0)),v(.62f,.18f,.38f),.04f),WOOD);{V w=sub(p,v(-.85f,.24f,0));f r=hypotf(w.x,w.y);U(fmaxf(fabsf(r-.22f)-.045f,fabsf(w.z)-.05f),DARK);U(fmaxf(fminf(fabsf(w.x),fabsf(w.y))-.025f,fmaxf(r-.22f,fabsf(w.z)-.03f)),WOOD);}for(int s=-1;s<=1;s+=2){U(cap(p,v(-.85f,.26f,s*.12f),v(1.35f,.66f,s*.34f),.045f,.04f),WOOD);U(cap(p,v(.45f,.5f,s*.30f),v(.50f,0,s*.32f),.045f,.04f),WOOD);}U(sack(sub(p,v(-.05f,.55f,0)),.95f,.15f),BEARD);U(tie(sub(p,v(-.05f,.55f,0)),.95f,.15f),DARK);break;}
 case 55:{U(cap(p,v(0,0,0),v(.04f,1.55f,0),.10f,.08f),WOOD);U(box(sub(p,v(.28f,1.35f,.06f)),v(.24f,.13f+.03f*sinf(p.x*14),.02f),.0f),SNOW);U(ell(sub(p,v(0,0,0)),v(.34f,.13f,.22f)),STONE);break;}
 case 56:{f t=bark(p,v(0,-.1f,0),v(-.12f,1.3f,0),.24f,.17f);t=smin(t,bark(p,v(-.12f,1.2f,0),v(-.95f,2.3f,.1f),.15f,.06f),.12f);t=smin(t,bark(p,v(-.12f,1.2f,0),v(.75f,2.45f,-.1f),.15f,.06f),.12f);t=fminf(t,cap(p,v(.3f,1.75f,0),v(1.15f,1.9f,.2f),.07f,.03f));t=fminf(t,cap(p,v(-.1f,1.3f,0),v(-.05f,2.7f,-.2f),.10f,.04f));U(t*.7f,WOOD);for(int i=0;i<30;i++){f a=i*2.4f,q=.35f+1.15f*sqrtf(h2(i,4));V c=v(cosf(a)*q-.05f,2.15f+.75f*h2(i,9),sinf(a)*.7f*q);U(ell(sub(p,c),v(.22f,.14f,.19f)),LEAF);if(i%4==0)U(len(sub(p,add(c,v(0,-.12f,.16f))))-.085f,SNOW);}break;}
 case 57:{U(ell(sub(p,v(0,.0f,0)),v(.75f,.20f,.42f)),STONE);{V c=sub(p,v(0,.25f,.16f));c=rx(c,-.7f);f h=fabsf(hypotf(c.x,c.y*.85f)-.17f)-.04f;h=fmaxf(h,fabsf(c.z)-.03f);h=fmaxf(h,-(fmaxf(fabsf(c.x)-.08f,c.y+.05f)));U(h,HOLE);}break;}
 case 58:{U(sack(p,1.05f,.06f),BEARD);U(tie(p,1.05f,.06f),DARK);break;}
 case 60:{for(int i=0;i<5;i++){static const f X[]={-.75f,.0f,.75f,-.35f,.45f},Z[]={-.5f,-.65f,-.45f,.05f,.1f},R[]={.35f,-.1f,-.4f,.9f,-1.15f};V c=sub(p,v(X[i],.30f,Z[i]));c=rz(c,R[i]);c=rx(c,.35f);f g=box(sub(c,v(0,.05f,0)),v(.27f,.42f,.09f),.04f);g=fmaxf(g,hypotf(c.x,fmaxf(c.y-.22f,0))-.28f);U(g,STONE);}break;}
 // --- внутри мельницы, вид прямо
 case 70:{for(int i=0;i<5;i++){static const f X[]={-.55f,.12f,.70f,-.22f,.42f},Y[]={0,0,0,.74f,.72f},L[]={.05f,-.04f,-.1f,.10f,-.12f};V c=sub(p,v(X[i],Y[i],-.1f*(i%2)));U(sack(c,.92f,L[i]),BEARD);U(tie(c,.92f,L[i]),DARK);}break;}
 case 71:case 72:{f a=k==71?-.75f:.85f;U(box(sub(p,v(0,.30f,0)),v(.30f,.30f,.18f),.03f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.30f,.42f,0)),v(.05f,.46f,.20f),.02f),DARK);V c=rz(sub(p,v(0,.55f,.16f)),a);U(cap(c,v(0,0,0),v(0,1.05f,0),.055f,.05f),METAL);U(cap(c,v(0,.92f,0),v(0,1.16f,0),.09f,.09f),WOOD);U(len(sub(p,v(0,.55f,.18f)))-.13f,METAL);break;}
 case 73:{U(box(sub(p,v(0,.85f,-.12f)),v(.85f,.85f,.06f),.02f),WALL);f fr=fmaxf(box(sub(p,v(0,.85f,0)),v(.92f,.92f,.12f),.02f),-box(sub(p,v(0,.85f,0)),v(.78f,.78f,.5f),0));U(fr,WOOD);static const f X[]={-.42f,.52f},Y[]={.55f,1.15f},R[]={.36f,.22f};for(int i=0;i<2;i++){V c=sub(p,v(X[i],Y[i],.05f));f r=hypotf(c.x,c.y),a=atan2f(c.x,c.y);f q=fmaxf(r-R[i]-.035f*(cosf(a*(i?9:13))>0),fabsf(c.z)-.06f);q=fmaxf(q,-(fmaxf(r-R[i]*.75f,R[i]*.40f-r)+(fabsf(sinf(a*2))<.25f?1:0)));U(q*.8f,METAL);U(len(c)-.08f,DARK);}for(int i=0;i<3;i++)U(cap(p,v(-.05f+.18f*i,.75f+.16f*(i&1),-.1f),v(-.05f+.18f*i,.75f+.16f*(i&1),.12f),.045f,.045f),METAL);break;}
 case 74:{U(box(sub(p,v(0,.70f,-.2f)),v(1.05f,.06f,.42f),.02f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.88f,.34f,.0f)),v(.07f,.34f,.07f),.01f),WOOD);U(box(sub(p,v(0,.22f,0)),v(.9f,.04f,.04f),.01f),WOOD);for(int i=0;i<7;i++){V c=sub(p,v(-.75f+i*.24f,.80f+.03f*(i%3),.05f));c=rz(c,(h2(i,3)-.5f)*.5f);U(box(c,v(.13f,.09f,.012f),0),SNOW);}U(cylY(sub(p,v(.78f,.88f,-.1f)),.10f,.13f),STONE);U(cylY(sub(p,v(-.80f,.92f,-.2f)),.05f,.16f),SNOW);U(ell(sub(p,v(-.80f,1.14f,-.2f)),v(.05f,.10f,.05f)),LIT);break;}
 case 75:{U(cap(p,v(0,0,0),v(0,1.75f,0),.09f,.06f),METAL);U(box(sub(p,v(0,.06f,0)),v(.45f,.07f,.25f),.02f),WOOD);V c=rz(sub(p,v(0,1.65f,0)),.22f);U(box(c,v(.95f,.045f,.045f),.02f),METAL);U(len(sub(p,v(0,1.80f,0)))-.09f,METAL);for(int s=-1;s<=1;s+=2){f ex=s*.93f*.976f,ey=1.65f-s*.93f*.218f*-1*-1;V q=sub(p,v(ex,ey-.85f,0));for(int j=-1;j<=1;j++)U(cap(p,v(ex,ey,0),v(ex+j*.30f,ey-.80f,j?0:.2f),.014f,.014f),METAL);f b=len(sub(q,v(0,.16f,0)))-.40f;b=fmaxf(b,-(len(sub(q,v(0,.22f,0)))-.39f));b=fmaxf(b,q.y-.04f);U(b*.7f,METAL);if(s>0)U(sack(sub(q,v(0,-.12f,0)),.45f,.1f),BEARD);}break;}
 case 76:{for(int i=0;i<7;i++)U(box(sub(p,v(0,.14f+i*.27f,-.15f*i)),v(.62f,.045f,.10f),.01f),WOOD);for(int s=-1;s<=1;s+=2)U(cap(p,v(s*.62f,0,.05f),v(s*.62f,1.95f,-1.0f),.06f,.055f),WOOD);break;}
 case 77:{U(box(sub(p,v(0,.95f,0)),v(.62f,.95f,.06f),.02f),DOOR);for(int i=0;i<2;i++)U(box(sub(p,v(-.05f,.45f+i*.95f,.07f)),v(.56f,.06f,.02f),.01f),METAL);f fr=fmaxf(box(sub(p,v(0,.95f,0)),v(.78f,1.05f,.10f),.02f),-box(sub(p,v(0,.92f,0)),v(.62f,.95f,.5f),0));U(fr,WOOD);U(cap(p,v(.40f,1.02f,.1f),v(.40f,.82f,.1f),.03f,.03f),METAL);break;}
 case 80:{for(int i=0;i<6;i++)U(cap(p,v(-.75f+i*.3f,0,0),v(-.75f+i*.3f,1.95f,0),.045f,.045f),METAL);for(int i=0;i<4;i++)U(box(sub(p,v(0,.25f+i*.5f,0)),v(.85f,.035f,.04f),.01f),METAL);break;}
 case 81:{U(box(sub(p,v(0,1.35f,-.05f)),v(.55f,.05f,.05f),.01f),WOOD);U(cap(p,v(.28f,1.35f,0),v(.28f,1.35f,.14f),.03f,.03f),METAL);f a=fabsf(hypotf(p.x-.28f,(p.y-1.02f)*.62f)-.18f)-.022f;a=fmaxf(a,fabsf(p.z-.08f)-.03f);U(a*.7f,DARK);U(fmaxf(fabsf(hypotf(p.x-.28f,p.y-.78f)-.09f)-.02f,fabsf(p.z-.1f)-.02f),METAL);U(box(sub(p,v(.28f,.98f,.12f)),v(.09f,.12f,.012f),0),SNOW);U(cylY(sub(p,v(-.30f,1.53f,0)),.11f,.13f),BEARD);break;}

 case 90:{f a=churchb(p,&m);U(a,m);break;}
 case 91:{for(int s=-1;s<=1;s+=2){U(cap(p,v(s*1.05f,0,.12f),v(s*.85f,2.1f,0),.10f,.08f),WOOD);U(cap(p,v(s*1.05f,0,-.42f),v(s*.86f,1.9f,0),.08f,.07f),WOOD);}U(cap(p,v(-1.15f,2.05f,0),v(1.15f,2.05f,0),.11f,.11f),WOOD);f a=bellf(sub(p,v(0,1.18f,0)),&m);U(a,m);break;}
 case 92:case 93:case 94:{U(fmaxf(box(sub(p,v(0,.10f,0)),v(1.35f,.12f,.62f),.03f),-box(sub(p,v(0,.22f,0)),v(1.24f,.08f,.51f),0)),STONE);U(ell(sub(p,v(0,.05f,0)),v(1.3f,.17f,.58f))-.02f*sinf(p.x*22),DARK);
  for(int i=0;i<10;i++){f x=-1.0f+.5f*(i%5)+.10f*h2(i,3),z=i<5?-.26f:.26f;V c=sub(p,v(x,.15f,z));c=ry(c,h2(i,5)*6);
   if(k==92){for(int j=0;j<3;j++)U(cap(c,v(0,0,0),v(.09f*(j-1),.50f+.10f*h2(i,j),.05f*(j-1)),.035f,.018f),LEAF);U(len(sub(c,v(.09f,.60f,.03f)))-.085f,SNOW);U(ell(c,v(.11f,.10f,.11f)),SNOW);}
   if(k==93){for(int j=0;j<5;j++){f a=j*1.257f;U(ell(rz(ry(sub(c,v(.13f*sinf(a),.10f,.13f*cosf(a))),a),.0f),v(.055f,.20f,.13f)),LEAF);}}
   if(k==94){U(cap(c,v(0,0,0),v(.06f,.45f,0),.022f,.015f),DARK);for(int j=0;j<3;j++)for(int s=-1;s<=1;s+=2)U(ell(sub(c,v(s*.09f+.02f*j,.12f+.14f*j,0)),v(.085f,.025f,.05f)),LEAF);U(cap(c,v(-.05f,.02f,.05f),v(.16f,.0f,.16f),.035f,.02f),HAIR);}}break;}
 case 96:{U(box(sub(p,v(0,.22f,0)),v(.42f,.24f,.36f),.03f),STONE);V c=sub(p,v(0,.44f,0));f a=atan2f(c.x,c.z);f k2=(hypotf(c.x,c.z*1.15f)-mix(.34f,.22f,ss(.0f,1.0f,c.y))-.025f*sinf(a*9))*.75f;k2=fmaxf(k2,fmaxf(c.y-1.12f,-c.y));U(k2,STONE);U(ell(sub(c,v(0,1.34f,.02f)),v(.23f,.28f,.23f)),SNOW);f ho=ell(sub(c,v(0,1.36f,-.05f)),v(.29f,.35f,.28f));ho=fmaxf(ho,-ell(sub(c,v(0,1.32f,.20f)),v(.21f,.28f,.26f)));U(ho*.8f,STONE);for(int s=-1;s<=1;s+=2)U(cap(c,v(s*.24f,.90f,.05f),v(s*.03f,.80f,.32f),.08f,.06f),STONE);break;}
 case 97:{U(box(sub(p,v(0,.05f,0)),v(.80f,.07f,.55f),.03f),SNOW);V c=sub(p,v(0,.13f,0));V q=v(c.x,-c.z*1.0f,c.y);f g=ringf(mul(q,1/.86f),.40f);U(fmaxf(g*.8f,fabsf(c.y)-.03f),HOLE);break;}
 case 98:{U(fmaxf(box(sub(p,v(0,.05f,0)),v(.86f,.07f,.60f),.03f),-box(p,v(.70f,.3f,.45f),0)),STONE);U(box(sub(p,v(0,-.10f,0)),v(.70f,.05f,.45f),0),HOLE);for(int i=0;i<3;i++)U(box(sub(p,v(0,.0f-.03f*i,.36f-.22f*i)),v(.66f,.04f,.07f),0),i==0?SNOW:STONE);V c=sub(p,v(1.25f,.12f,.1f));c=rz(c,-.12f);U(box(c,v(.42f,.06f,.55f),.03f),SNOW);break;}
 case 99:{f top=1.45f-.9f*jag(p.x*.8f,11);f k2=box(sub(p,v(0,.7f,0)),v(1.5f,.9f,.20f),.02f);for(int i=0;i<2;i++){f x=p.x+.72f-1.44f*i;f w=p.y<.75f?fabsf(x)-.42f:hypotf(x,p.y-.75f)-.42f;k2=fmaxf(k2,-w);}k2=fmaxf(k2,(p.y-top)*.6f);U(k2*.7f,STONE);U(box(sub(p,v(0,.05f,0)),v(1.55f,.10f,.27f),.02f),STONE);break;}
 case 100:{U(fminf(box(sub(p,v(0,.5f,0)),v(.10f,.55f,.08f),.02f),box(sub(p,v(0,.72f,0)),v(.30f,.09f,.08f),.02f)),STONE);U(ell(p,v(.34f,.14f,.26f)),STONE);break;}
 // --- красильня, вид прямо
 case 110:case 111:{f a=vatb(p,.78f,1.05f,k==111,&m);U(a,m);U(box(sub(p,v(0,.06f,.0f)),v(1.0f,.07f,.7f),.02f),STONE);if(k==111)for(int s=-1;s<=1;s+=2){V c=sub(p,v(s*.34f,1.02f,.62f));U(box(c,v(.15f,.36f+.04f*s,.03f),.02f)-.01f*sinf(c.x*30),SNOW);}else{V c=sub(p,v(.10f,1.05f,.1f));c=rz(c,-.45f);U(cap(c,v(0,-.2f,0),v(0,.75f,0),.04f,.045f),WOOD);}break;}
 case 112:{f a=vatb(p,1.02f,.92f,0,&m);U(a,m);U(box(sub(p,v(0,.05f,0)),v(1.2f,.09f,.9f),.02f),STONE);for(int i=0;i<2;i++)U(box(sub(p,v(0,.10f+.12f*i,1.05f-.14f*i)),v(.45f,.07f,.12f),.01f),STONE);break;}
 case 113:{U(fmaxf(box(sub(p,v(0,.98f,0)),v(.98f,1.05f,.16f),.02f),-box(sub(p,v(0,.90f,0)),v(.76f,.92f,.5f),0)),WALL);U(box(sub(p,v(0,.90f,-.05f)),v(.78f,.94f,.05f),.01f),SNOW);V c=sub(p,v(0,.98f,.03f));f g=ringf(c,.50f);U(fmaxf(g*.8f,fabsf(c.z)-.05f),HOLE);U(fmaxf(fabsf(hypotf(c.x,c.y)-.70f)-.02f,fabsf(c.z)-.04f),HOLE);break;}
 case 114:case 115:{U(fmaxf(box(sub(p,v(0,1.02f,0)),v(1.02f,.78f,.09f),.02f),-box(sub(p,v(0,1.02f,0)),v(.90f,.66f,.5f),0)),WALL);U(box(sub(p,v(0,1.02f,-.03f)),v(.92f,.68f,.03f),0),k==115?SNOW:DARK);if(k==115){V c=sub(p,v(0,.98f,.02f));f g=1e9;
   {f x=c.x,y=c.y;f q=hypotf(x,y-.30f)-.10f;q=fminf(q,fmaxf(fabsf(x)-mix(.30f,.07f,ss(-.55f,.18f,y)),fabsf(y+.18f)-.37f));q=fminf(q,fmaxf(fabsf(y-.46f)-.05f-.04f*cosf(x*60),fabsf(x)-.11f));g=fminf(g,q);}
   {f x=c.x+.56f,y=c.y+.06f;f q=hypotf(x,y-.26f)-.09f;q=fminf(q,fmaxf(fabsf(x)-mix(.20f,.09f,ss(-.45f,.15f,y)),fabsf(y+.17f)-.32f));q=fminf(q,cap(v(x,y,0),v(.05f,.06f,0),v(.30f,-.02f,0),.03f,.025f));g=fminf(g,q);}
   {f x=c.x-.56f,y=c.y+.20f;f q=hypotf(x,y-.22f)-.08f;q=fminf(q,fmaxf(fabsf(x)-mix(.13f,.07f,ss(-.30f,.10f,y)),fabsf(y+.11f)-.24f));q=fminf(q,cap(v(x,y,0),v(-.05f,.04f,0),v(-.30f,.10f,0),.028f,.022f));g=fminf(g,q);f dr=fmaxf(fabsf(x)-.13f,fabsf(y+.06f)-.08f);g=fmaxf(g,-(fabsf(dr)-.018f));}
   U(fmaxf(g*.8f,fabsf(c.z)-.03f),HOLE);}
   for(int i=0;i<3;i++){V c=sub(p,v(-.55f+.55f*i,.16f,.12f));U(cylY(c,.055f,.10f),SNOW);U(cylY(sub(c,v(0,-.12f,0)),.12f,.03f),STONE);if(k==115)U(ell(sub(c,v(0,.17f,0)),v(.045f,.09f,.045f)),LIT);}break;}
 case 116:{for(int i=0;i<3;i++)U(box(sub(p,v(0,.35f+.55f*i,-.1f)),v(.85f,.04f,.20f),.01f),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(p,v(s*.85f,.9f,-.1f)),v(.05f,.90f,.20f),.01f),WOOD);U(box(sub(p,v(0,.9f,-.30f)),v(.85f,.9f,.02f),0),WALL);for(int i=0;i<8;i++){f x=-.62f+.36f*(i%4)+.06f*h2(i,2),y=(i<4?.39f:.94f);V c=sub(p,v(x,y+.12f,0));if(i==2||i==5){U(box(c,v(.10f,.12f,.12f),.01f),SNOW);}else{U(cylY(c,.09f,.11f),i&1?BEARD:DARK);U(cylY(sub(c,v(0,.13f,0)),.06f,.03f),WOOD);}}U(box(rx(sub(p,v(-.1f,1.62f,.0f)),-.3f),v(.30f,.14f,.02f),0),SNOW);break;}
 }
 *o=id;return d;}
static f sprite3(V p){ if(S<200)return thing(p,S,&ID);if(S<300)return body(ro4(p,DIR),S-200,T,FRM>=0,&ID);return dog(DIR==9?p:ro4(p,DIR),&ID);}
/* ---- портреты ---- */
static f port(V p,int k,int*o){
 f d=1e9;int id=0;f br=.012f*sinf(T);p.y-=br*(p.y>-1?1:.4f);V h=ry(p,k==3?.22f:k==2?-.10f:-.24f);h=rx(h,k==3?.08f:.0f);
 f hx=k==2?.60f:k==1?.55f:k==3?.48f:.53f,hy=k==1?.60f:.68f;
 f kk=ell(h,v(hx,hy,.55f));kk=smin(kk,ell(sub(h,v(0,k==1?-.36f:-.42f,.13f)),v(k==2?.40f:k==0?.34f:.29f,.27f,.33f)),.18f);
 f nl=k==2||k==4?.74f:k==1?.61f:.66f,nr=k==2?.115f:k==4?.105f:k==1?.065f:.08f;kk=smin(kk,cap(h,v(0,.10f,.50f),v(0,-.13f,nl),.05f,nr),.07f);
 if(k==0||k==1)for(int s=-1;s<=1;s+=2)kk=smin(kk,ell(sub(h,v(s*.30f,-.17f,.36f)),v(.16f,.14f,.15f)),.1f);
 if(k==3||k==4)for(int s=-1;s<=1;s+=2)kk+=.022f*ss(.035f,0,fabsf(fabsf(h.x)-.19f-(-.15f-h.y)*.55f))*(h.y<-.14f&&h.y>-.44f)+.015f*ss(.02f,0,fabsf(h.y-.40f-.03f*sinf(h.x*9)))*(h.z>0);
 if(k==2)kk=smin(kk,box(sub(h,v(0,.24f,.43f)),v(.34f,.05f,.12f),.05f),.07f);
 if(kk*.75f<d){d=kk*.75f;id=FACE;GK=k;GU=h.z<0?9:h.x;GV=h.y;}
 for(int s=-1;s<=1;s+=2)if(k==1||k==2||k==4)U(ell(sub(h,v(s*(hx-.0f),-.03f,.02f)),v(.08f,.15f,.11f)),SKIN);
 U(cap(p,v(0,-.4f,-.06f),v(0,-1.0f,-.08f),k==2?.33f:k==1?.18f:.22f,k==2?.40f:.26f),SKIN);
 V c=sub(p,v(0,k==1?-1.72f:-1.88f,-.08f));f a=atan2f(c.x,c.z);f w=k==2?1.55f:k==1?.88f:k==3?1.05f:1.22f;f e=ell(c,v(w,k==2?1.18f:1.08f,.72f))-.02f*sinf(a*14);if(e*.7f<d){d=e*.7f;id=k==0?PAT:k==1?PAT:CLOTH;GK=k==0?1:6;GU=k==1?0:a*5.2f;GV=c.y*(k==1?4.6f:3.6f);}
 if(k==0){f s=ell(sub(h,v(0,.10f,-.10f)),v(.66f,.76f,.64f));f in=ell(sub(h,v(0,-.05f,.45f)),v(.47f,.60f,.7f));s=fmaxf(s,-in)-.012f*sinf(h.y*16+h.x*4);if(s*.8f<d){d=s*.8f;id=PAT;GK=4;GU=atan2f(h.x,h.y)*3.2f;GV=h.z*4+hypotf(h.x,h.y)*3;}
  f hr=ell(sub(h,v(0,.30f,.12f)),v(.47f,.34f,.42f))-.012f*sinf(h.x*40);hr=fmaxf(hr,-(h.y-.36f-.35f*fabsf(h.x)*0));U(hr*.8f,HAIR);U(ell(sub(h,v(0,-.76f,.30f)),v(.22f,.13f,.14f)),CLOTH);for(int s2=-1;s2<=1;s2+=2)U(cap(h,v(s2*.08f,-.78f,.36f),v(s2*.30f,-1.05f,.45f),.10f,.05f),CLOTH);
  f ap=ell(c,v(w+.03f,1.11f,.76f));ap=fmaxf(ap,fmaxf(fabsf(c.x)-.42f,-c.z));ap=fmaxf(ap,c.y-.72f);U(ap*.7f,SNOW);for(int s2=-1;s2<=1;s2+=2)U(fmaxf(ell(c,v(w+.035f,1.115f,.765f)),fabsf(fabsf(c.x)-.36f)-.05f)*.7f,SNOW);}
 if(k==1){f s=ell(sub(h,v(0,.16f,-.10f)),v(.64f,.60f,.60f))-.07f*sinf(h.x*13)*sinf(h.y*13+1)*sinf(h.z*13);s=fmaxf(s,h.z-.18f-.34f*ss(.20f,.42f,h.y));U(s*.6f,HAIR);V b=sub(p,v(.55f,-1.18f,.72f));b=rz(b,.2f);b=rx(b,-.5f);U(box(b,v(.34f,.42f,.04f),.02f),SNOW);U(fmaxf(box(b,v(.28f,.36f,.05f),0),.01f*0+fabsf(b.y*7-roundf(b.y*7))/7-.014f),HOLE);U(cap(p,v(.95f,-1.5f,.4f),v(.78f,-1.42f,.78f),.11f,.10f),SKIN);}
 if(k==2){f bw=mix(.24f,.56f,ss(-1.35f,-.35f,h.y));f bd=(hypotf(h.x,(h.z-.06f)*1.1f)-bw-.035f*sinf(h.x*26+3*sinf(h.y*7)))*.5f;bd=fmaxf(bd,fmaxf(h.y+.20f-.55f*ss(.30f,.56f,fabsf(h.x)),-h.y-1.25f));bd=fmaxf(bd,-h.z-.02f);f mo=ell(sub(h,v(0,-.36f,.66f)),v(.17f,.045f,.2f));bd=fmaxf(bd,-mo);U(bd,HAIR);U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.255f,.62f),v(.36f,-.36f,.42f),.075f,.045f)-.015f*sinf(h.x*40),HAIR);
  f ap=ell(c,v(w+.03f,1.21f,.76f));ap=fmaxf(ap,fmaxf(fabsf(c.x)-.62f,-c.z));ap=fmaxf(ap,c.y-.62f);U(ap*.7f,DARK);V hm=sub(p,v(-1.05f,-1.15f,.70f));hm=rz(hm,.35f);U(cap(hm,v(0,-.7f,0),v(0,.45f,0),.055f,.055f),WOOD);U(box(sub(hm,v(0,.55f,0)),v(.30f,.14f,.14f),.03f),METAL);}
 if(k==3){f hr=ell(sub(h,v(0,.16f,-.02f)),v(.53f,.60f,.54f))-.012f*sinf(h.x*36);hr=fmaxf(hr,-(h.y-.30f+.55f*0+.25f*(.25f-fabsf(h.x))));U(hr,BEARD);U(len(sub(h,v(0,.74f,-.15f)))-.20f-.012f*sinf(h.x*40),BEARD);f s=ell(sub(h,v(0,-.02f,-.16f)),v(.66f,.80f,.60f))-.02f*sinf(h.y*12+h.x*5);s=fmaxf(s,-ell(sub(h,v(0,-.02f,.45f)),v(.50f,.72f,.75f)));s=fmaxf(s,h.y-.45f);U(s*.7f,CLOTH);
  f q=(hypotf(p.x,p.z)-mix(1.18f,.45f,ss(-1.7f,-.65f,p.y))-.035f*sinf(atan2f(p.x,p.z)*11+p.y*4))*.6f;q=fmaxf(q,fmaxf(p.y+.62f,-p.y-2.2f));U(q,CLOTH);U(len(sub(p,v(.0f,-.92f,.86f)))-.12f,METAL);}
 if(k==4){f ca=fmaxf(ell(sub(h,v(0,.26f,-.03f)),v(.60f,.52f,.58f)),-(h.y-.32f));U(ca*.8f,STRIPE);U(cylY(sub(h,v(0,.33f,.04f)),.98f,.03f)-.03f+.0f,STRIPE);f bw=mix(.10f,.52f,ss(-1.25f,-.25f,h.y));f bd=(hypotf(h.x,(h.z-.12f)*1.15f)-bw-.04f*sinf(h.x*22+3*sinf(h.y*5)))*.5f;bd=fmaxf(bd,fmaxf(h.y+.22f-.4f*ss(.36f,.52f,fabsf(h.x)),-h.y-1.2f));bd=fmaxf(bd,-h.z-.05f);bd=fmaxf(bd,-ell(sub(h,v(0,-.36f,.68f)),v(.15f,.05f,.2f)));U(bd,BEARD);U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.25f,.60f),v(.34f,-.40f,.42f),.07f,.03f),BEARD);U(cap(p,v(1.05f,-1.9f,.6f),v(1.42f,1.8f,.1f),.045f,.025f),WOOD);}
 if(k==6){f s=ell(sub(h,v(0,.08f,-.10f)),v(.72f,.84f,.68f));f in=ell(sub(h,v(0,-.06f,.46f)),v(.50f,.66f,.72f));s=fmaxf(s,-in)-.016f*sinf(h.y*12+h.x*5);U(s*.7f,BEARD);U(cap(h,v(0,.72f,-.22f),v(0,.95f,-.62f),.22f,.06f)*.8f,BEARD);U(ell(sub(h,v(0,-.86f,.10f)),v(.62f,.20f,.46f))-.025f*sinf(h.x*13+h.z*6),BEARD);{f ro=fabsf(hypotf(c.x*1.0f,(c.y-.30f)*.72f)-.62f)-.035f-.012f*sinf(atan2f(c.x,c.y)*40);f fr=ell(c,v(w+.05f,1.13f,.79f));U(fmaxf(ro,fabsf(fr)-.05f)*.6f*(c.z>0?1:1)+(c.z>0?0:1.f),WOOD);}}
 if(k==5){f ca=ell(sub(h,v(-.03f,.36f,-.02f)),v(.64f,.36f,.60f));ca=fmaxf(ca,-(h.y-.30f));ca=smin(ca,ell(sub(h,v(.10f,.58f,-.05f)),v(.66f,.17f,.56f)),.10f);U(ca*.8f,BEARD);U(box(rx(sub(h,v(0,.34f,.56f)),.25f),v(.40f,.035f,.20f),.03f),HAIR);
  U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.235f,.62f),v(.20f,-.30f,.55f),.075f,.065f)-.012f*sinf(h.x*44),BEARD);U(cap(v(fabsf(h.x),h.y,h.z),v(.20f,-.30f,.55f),v(.30f,-.62f,.44f),.065f,.025f)-.010f*sinf(h.y*40),BEARD);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.52f,.10f,-.05f)),v(.10f,.24f,.22f))-.01f*sinf(h.y*40),BEARD);
  U(ell(sub(h,v(0,-.80f,.16f)),v(.40f,.15f,.30f))-.02f*sinf(h.x*16),SNOW);f ap=ell(c,v(w+.07f,1.15f,.80f));ap=fmaxf(ap,fmaxf(fabsf(c.x)-.55f,-c.z));ap=fmaxf(ap,c.y-.62f);U(ap*.7f,SNOW);for(int s2=-1;s2<=1;s2+=2)U(fmaxf(ell(c,v(w+.085f,1.165f,.815f)),fabsf(fabsf(c.x)-.48f)-.06f)*.7f,SNOW);}
 *o=id;return d;}

enum{SIL=30,FLOUR,LETTER,CRUST,MOON};
static int GL(int k,int x,int y){static const unsigned short F[]={0x5FDD/*М*/&0x7fff,0x2BED/*А*/,0x6BA4/*Р*/,0x7492/*Т*/,0x5DED/*И*/,0x7B6F/*О*/,0x56D5,0x7927};static const char*G[]={"101111111101101","010101111101101","110101110100100","111010010010010","101101111111101","111101101101111","101110100110101","111100110100111"};(void)F;if(x<0||y<0||x>2||y>4)return 0;return G[k&7][y*3+x]=='1';}
static f fall1(f x,f y,f k){ // сыплющаяся мука
 int i=(int)floorf(x*26);f sp=3+4*h2(i,(int)k);return h2(i,(int)floorf(y*13+T/6.28318f*24*1.0f)+(int)(k*7)*0+((int)(sp)*0))>.60f?1:0;}

static f m_abbey(V p,int*o){f d=1e9;int id=0,m;f g=p.y-.06f*fbm(p.x*1.2f,p.z*1.2f)-.25f*ss(2,-3,p.z);U(g*.7f,SNOW);
 {V c=sub(p,v(.75f,.22f,-3.0f));c=ry(c,.20f);c=mul(c,1/1.22f);f k=churchb(c,&m)*1.22f;U(k,m);}
 {V c=sub(p,v(-2.35f,.02f,.9f));c=ry(c,.45f);for(int s=-1;s<=1;s+=2)U(cap(c,v(s*1.05f,0,.12f),v(s*.85f,2.1f,0),.10f,.08f),WOOD);U(cap(c,v(-1.15f,2.05f,0),v(1.15f,2.05f,0),.11f,.11f),WOOD);f k=bellf(rz(sub(c,v(0,1.95f,0)),.05f*sinf(T)),&m);V bb=add(rz(sub(c,v(0,1.95f,0)),.05f*sinf(T)),v(0,.77f,0));k=bellf(bb,&m);U(k,m);}
 {V k=sub(p,v(1.05f,.02f,2.9f));k=ry(k,2.9f);f h=man(k,0,0,-.05f,&m);U(h,m);}
 for(int i=0;i<3;i++){static const f X[]={4.4f,-4.6f,3.1f},Z[]={-1.0f,-3.f,.6f};V c=sub(p,v(X[i],0,Z[i]));if(i<2){f t=cap(c,v(0,-.1f,0),v(.10f,1.5f,0),.11f,.05f);t=smin(t,cap(c,v(.10f,1.4f,0),v(-.32f,2.6f,.1f),.05f,.012f),.05f);t=smin(t,cap(c,v(.05f,1.0f,0),v(.72f,2.0f,-.1f),.045f,.012f),.05f);U(t,WOOD);}else U(fminf(box(sub(c,v(0,.5f,0)),v(.10f,.55f,.08f),.02f),box(sub(c,v(0,.72f,0)),v(.30f,.09f,.08f),.02f)),STONE);}
 *o=id;return d;}
static f m_bell(V p,int*o){f d=1e9;int id=0,m;U(p.y+1.7f-.05f*fbm(p.x*3,p.z*3),SNOW);
 for(int s=-1;s<=1;s+=2)U(cap(p,v(s*2.15f,-1.8f,.2f),v(s*1.75f,2.5f,0),.19f,.16f),WOOD);U(cap(p,v(-2.4f,2.45f,0),v(2.4f,2.45f,0),.22f,.22f),WOOD);
 {f sw=.52f*sinf(T);V c=rz(sub(p,v(0,2.35f,0)),sw);c=add(c,v(0,1.62f,0));c=mul(c,1/1.85f);f k=bellf(c,&m)*1.85f;U(k,m);f t2=.52f*sinf(T-.9f)*1.5f;V q=rz(sub(p,v(0,1.75f,0)),t2);U(cap(q,v(0,0,0),v(0,-1.7f,0),.05f,.05f),DARK);U(len(sub(q,v(0,-1.75f,0)))-.19f,METAL);}
 {V k=sub(p,v(1.95f,-1.7f,1.25f));k=ry(k,-1.05f);f h=body(mul(k,1/1.25f),8,0,0,&m)*1.25f;U(h,m);}
 *o=id;return d;}
static f m_vats(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);
 {f z=p.z;f zz=z-2.9f*roundf(z/2.9f);f r=p.y<2.2f?fabsf(p.x)-2.55f:hypotf(p.x,p.y-2.2f)-2.55f;f k=-r;f arch=fmaxf(fabsf(r+.12f)-.16f,fabsf(zz)-.22f);U(k*.8f,STONE);U(arch*.8f,SNOW);U((p.z+10.5f),WALL);}
 for(int s=-1;s<=1;s+=2)for(int i=0;i<3;i++){V c=sub(p,v(s*1.62f,0,.6f-2.9f*i));f k=vatb(c,.66f,.88f,(s>0)==(i&1),&m);U(k,m);}
 {V c=sub(p,v(0,0,-10.2f));S=113;U(box(sub(c,v(0,1.1f,0)),v(.8f,1.1f,.1f),.02f),LIT);S=12;f g=ringf(sub(c,v(0,1.2f,.1f)),.5f);U(fmaxf(g*.8f,fabsf(c.z-.1f)-.05f),HOLE);}
 {V k=sub(p,v(-.15f,0,-1.6f));k=ry(k,3.1f);f h=man(k,0,0,0,&m);U(h,m);}
 *o=id;return d;}
static f m_girl(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);U(p.z+2.2f,WALL);
 {V c=sub(p,v(.15f,0,.15f));U(vatb(c,.95f,.98f,1,&m),m);}
 {V k=sub(p,v(-1.45f,0,.0f));k=ry(k,.85f);f h=body(mul(k,1/1.55f),11,0,0,&m)*1.55f;U(h,m);U(cap(p,v(-.95f,1.15f,.35f),v(.12f+.25f*sinf(T),.95f,.25f+.2f*cosf(T)),.05f,.05f),WOOD);}
 {V c=sub(p,v(1.65f,0,.35f));for(int i=0;i<3;i++){f a=i*2.1f;U(cap(c,v(.30f*sinf(a),0,.30f*cosf(a)),v(.16f*sinf(a),.62f,.16f*cosf(a)),.05f,.05f),WOOD);}U(cylY(sub(c,v(0,.64f,0)),.36f,.05f),WOOD);V k=sub(c,v(0,.68f+.03f*fabsf(sinf(T*2)),0));k=ry(k,-.75f);f h=body(mul(k,1/1.55f),9,0,0,&m)*1.55f;U(h,m);}
 for(int i=0;i<3;i++){V c=sub(p,v(-1.9f+1.9f*i,3.45f,-1.2f));f w=.10f*sinf(c.x*4-T+i)*cl(-c.y,0,1);f k=box(sub(c,v(0,-.62f,w)),v(.62f,.62f+.06f*i,.03f),.0f)*.6f;if(k<d){d=k;id=PAT;GK=i==0?0:i==1?3:5;GU=c.x*4;GV=c.y*4;}}
 U(hypotf(p.y-3.48f,p.z+1.2f)-.035f,WOOD);*o=id;return d;}
static f m_lesson(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);{f r=p.y<2.4f?fabsf(p.x)-3.2f:hypotf(p.x,p.y-2.4f)-3.2f;U(-r*.8f,STONE);U(p.z+2.6f,STONE);}
 {V c=sub(p,v(0,0,.1f));U(vatb(c,1.12f,.86f,1,&m),m);}
 {V k=sub(p,v(-1.75f,0,.0f));k=ry(k,.95f);f h=body(mul(k,1/1.6f),11,0,0,&m)*1.6f;U(h,m);}
 {V k=sub(p,v(1.72f,0,.0f));k=ry(k,-.85f+.03f*sinf(T));f h=body(mul(k,1/1.62f),10,0,0,&m)*1.62f;if(h<d){d=h;id=m;if(m==PAT){GK=0;GU=atan2f(k.x,k.z)*4;GV=k.y*3;}}
  U(cap(p,v(1.25f,1.38f,.25f),v(.55f,1.18f+.03f*sinf(T),.35f),.12f,.085f),SKIN);U(len(sub(p,v(.48f,1.16f+.03f*sinf(T),.36f)))-.11f,SKIN);}
 for(int i=0;i<6;i++){f t=T/6.28318f+i/6.f;t-=floorf(t);f a=i*2.1f+t*3;V c=sub(p,v(.62f*cosf(a)*(1-t*.5f),.95f+t*1.7f,.1f+.55f*sinf(a)*(1-t*.5f)));U(len(c)-.055f*(1-t),LIT);}
 *o=id;return d;}
static f m_dno(V p,int*o){f d=1e9;int id=0;f r=hypotf(p.x,p.z);{f a=atan2f(p.x,p.z)*12/3.14159f;a-=roundf(a);f R=2.0f+.42f*p.y*.5f;f k=(R-r)+.02f*ss(.10f,.03f,fabsf(a));U(k*.7f,WOOD);U(fmaxf(fabsf(r-R)-.10f,fabsf(fabsf(p.y-1.45f)-.02f)-.07f),METAL);U(fmaxf(fabsf(r-R)-.07f,fabsf(p.y-.55f)-.07f),METAL);U(fmaxf(fabsf(r-R)-.16f,fabsf(p.y-2.55f)-.10f),METAL);}
 U(p.y+.004f*sinf(r*16-T*2),SIL);
 // отражения лежат на воде
 {V q=v(p.x,-(p.z),p.y);f w=.04f*sinf(q.y*9+T*2);f x=q.x+w;f g=1e9;f fx=x-.05f,fy=q.y-.55f;f rr=hypotf(fx,fy),a=atan2f(fy,fx);f R=.48f+.10f*cosf(4*a+.5f);f pet=rr-R;pet=fmaxf(pet,-(rr-.13f));f cut=.035f-fabsf(sinf(2*a+.25f))*rr*.5f;pet=fmaxf(pet,cut);if(fmaxf(pet*.6f,fabsf(p.y)-.03f)<d){d=fmaxf(pet*.6f,fabsf(p.y)-.03f);id=RED;}
  f st=fmaxf(fabsf(x-.05f-.06f*sinf(q.y*5))-.03f,fmaxf(q.y-.10f,-q.y-.75f));g=fminf(g,st);
  for(int s=-1;s<=1;s+=2){f hx=x-s*.92f-.05f,hy=q.y+.72f;f h=hypotf(hx,fmaxf(hy,0)*.8f)-.36f;h=fmaxf(h,-hy-.46f);f sl=fmaxf(fabsf(hy-.02f)-.045f,fabsf(hx)-.26f);h=fmaxf(h,-sl);h=fmaxf(h,-fmaxf(fabsf(hx)-.02f,fabsf(hy+.22f)-.18f));f sh=fmaxf(hypotf(hx,(hy+.95f)*1.4f)-.55f,hy+.50f);g=fminf(g,fminf(h,sh));}
  U(fmaxf(g*.6f,fabsf(p.y)-.03f),FLOUR);}
 *o=id;return d;}
static f m_izba(V p,int*o){f d=1e9;int id=0,m;U(p.z+2.0f,WALL);U(p.y+1.2f,GROUND);
 {V c=sub(p,v(0,.55f,.35f));U(box(c,v(1.9f,.07f,.75f),.02f),WOOD);U(fmaxf(box(sub(c,v(0,-.45f,.5f)),v(1.6f,.05f,.05f),.01f),-10),WOOD);for(int s=-1;s<=1;s+=2)U(box(sub(c,v(s*1.65f,-.9f,.45f)),v(.09f,.9f,.09f),.01f),WOOD);}
 {V c=sub(p,v(.05f,.62f,.45f));U(cylY(sub(c,v(0,.16f,0)),.07f,.17f),SNOW);U(cylY(sub(c,v(0,.02f,0)),.18f,.03f),METAL);U(ell(sub(c,v(.012f*sinf(T*3),.44f+.02f*sinf(T*2),0)),v(.055f,.13f,.055f)),LIT);}
 {V c=sub(p,v(-.62f,.62f,.62f));f rr=mix(.17f,.24f,cl(c.y/.36f,0,1));f k=fmaxf(hypotf(c.x,c.z)-rr,fmaxf(c.y-.36f,-c.y));U(k*.8f,WOOD);U(fmaxf(hypotf(c.x,c.z)-rr+.03f,fabsf(c.y-.36f)-.012f),HOLE);U(fmaxf(fabsf(hypotf(c.x,c.y-.36f)-.23f)-.018f,fmaxf(fabsf(c.z)-.02f,.36f-c.y)),METAL);}
 {V k=sub(p,v(-1.45f,-.62f,-.25f));k=ry(k,.70f);k=rx(k,.04f+.02f*sinf(T));f h=body(mul(k,1/1.65f),1,0,0,&m)*1.65f;U(h,m);{V q=mul(sub(k,v(0,0,0)),1/1.65f);V hh=sub(q,v(0,1.24f,.02f));f be=(hypotf(hh.x,(hh.z-.10f)*1.1f)-mix(.08f,.22f,ss(-.45f,-.1f,hh.y))-.02f*sinf(hh.x*30))*1.0f;be=fmaxf(be,fmaxf(hh.y+.11f,-hh.y-.42f));be=fmaxf(be,-hh.z);U(be,BEARD);}}
 {V k=sub(p,v(1.45f,-.60f,-.25f));k=ry(k,-.70f);f h=body(mul(k,1/1.65f),0,0,0,&m)*1.65f;U(h,m);}
 {V q=sub(p,v(.0f,2.35f,-1.95f));U(box(q,v(.5f,.45f,.04f),0),SIL);f b=box(q,v(.62f,.57f,.09f),.01f);b=fmaxf(b,-fmaxf(fabsf(fabsf(q.x)-.25f)-.21f,fabsf(fabsf(q.y)-.23f)-.19f));U(b,WOOD);}
 *o=id;return d;}
static f m_hands(V p,int*o){f d=1e9;int id=0,m;U(p.y+.01f,GROUND);
 {f r=hypotf(p.x,p.z);U(fmaxf(fabsf(r-3.0f)-.05f,fabsf(p.y)-.03f),SNOW);}
 for(int i=1;i<7;i++){f a=i*6.28318f/7+.12f*sinf(T);V c=sub(p,v(1.95f*sinf(a),.05f*fabsf(sinf(T*2+i)),1.95f*cosf(a)));V k=ry(c,.5f*sinf(a));
  f cn=(hypotf(k.x,k.z)-mix(.46f,.13f,ss(.0f,1.02f,k.y)))*.7f;cn=fmaxf(cn,fmaxf(k.y-1.1f,.02f-k.y));if(cn<d){d=cn;id=PAT;GK=i;GU=atan2f(k.x,k.z)*2.6f;GV=k.y*3.4f;}
  U(len(sub(k,v(0,1.30f,0)))-.25f,SNOW);for(int s=-1;s<=1;s+=2)U(len(sub(k,v(s*.09f,1.32f,.22f)))-.04f,HOLE);
  for(int s=-1;s<=1;s+=2){if(i==1&&s<0||i==6&&s>0)continue;f a2=a+s*3.14159f/7;V e=v(1.95f*sinf(a2)*.95f,.62f,1.95f*cosf(a2)*.95f);V sh=v(1.95f*sinf(a),.92f,1.95f*cosf(a));U(cap(p,sh,e,.085f,.07f),SKIN);}}
 {f g=fmaxf(fabsf(hypotf(p.x,p.z-1.95f)-.40f)-.03f,fabsf(p.y)-.03f);if(sinf(atan2f(p.x,p.z-1.95f)*8)>0)U(g+.0f,SNOW);}
 (void)m;*o=id;return d;}

static f birch(V c,f H,f R,int sd,int*o){f d=1e9;int id=0;f ln=(h2(sd,1)-.5f)*.35f;f t=cap(c,v(0,-.2f,0),v(ln,H,0),R,R*.45f);
 for(int i=0;i<5;i++){f y=H*(.42f+.12f*i),s=i&1?1:-1,L=(.55f+.5f*h2(sd,i+3))*(1.25f-.16f*i)*H*.23f;V a=v(ln*y/H,y,0),b=v(ln*y/H+s*L,y+L*.95f,.25f*(h2(sd,i+9)-.5f));t=smin(t,cap(c,a,b,R*.34f,R*.10f),.04f);V e=v(mix(a.x,b.x,.55f),mix(a.y,b.y,.55f),0);t=fminf(t,cap(c,e,v(e.x+s*.02f,e.y+L*.72f,.0f),R*.16f,R*.05f));}
 if(t<d){d=t;id=BIRCHM;}*o=id;return d;}
static f bmark(V p){f y=p.y*4.6f,a=atan2f(p.x,p.z)*1.6f;int j=(int)floorf(y);f fy=y-j,u=a*1.0f+h2(j,7)*3.f;int i=(int)floorf(u);f fu=u-i;if(h2(i+20,j+3)>.52f&&fy>.30f&&fy<.62f&&fu<.62f)return 0;if(p.y<.22f&&h2((int)floorf(a*4),(int)floorf(p.y*14))>.55f)return 0;return 1;}
static f firs(V c,f H,int*o){f d=1e9;int id=0;U(cap(c,v(0,-.1f,0),v(0,H*.4f,0),.12f,.09f),DARK);f a=atan2f(c.x,c.z);for(int i=0;i<4;i++){f y0=H*(.16f+.19f*i),r0=H*(.34f-.065f*i),h1=H*.34f;f q=(c.y-y0)/h1;f k=(hypotf(c.x,c.z)-r0*(1-q)*(1+.10f*cosf(a*7+i*2)))*.62f;k=fmaxf(k,fmaxf(c.y-y0-h1,y0-c.y-.03f*cosf(a*7+i*2)));U(k,SNOW);f sh=(hypotf(c.x,c.z)-r0*.94f)*.7f;U(fmaxf(sh,fabsf(c.y-y0+.035f)-.03f),LEAF);}*o=id;return d;}

static f grove(V p,f x0,f z0,f st,f gap,int sd,int*o){ // ряд берёз по обе стороны от дороги
 f d=1e9;int id=0,m;int j0=(int)roundf((p.z-z0)/st);for(int q=-1;q<=1;q++){int j=j0+q;if(j>0)continue;for(int s=-1;s<=1;s+=2)for(int r=0;r<2;r++){f x=x0+s*(gap+1.9f*r+.9f*h2(j*3+r,s+sd));V c=sub(p,v(x,0,z0+j*st+st*.7f*(h2(j,s*2+r+sd)-.5f)));if(fabsf(c.x)>1.5f){U(fabsf(c.x)-.95f,id);continue;}f b=birch(c,3.6f+1.5f*h2(j,r+sd),.17f+.06f*h2(j+r,sd),(j&31)*7+r+s+40,&m);U(b,m);}}*o=id;return d;}
static f snowg(V p){return p.y-.10f*fbm(p.x*.8f,p.z*.8f)-.02f*fbm(p.x*4,p.z*4);}
static f m_les(V p,int*o){f d=1e9;int id=0,m;U(snowg(p)*.8f,SNOW);{f a=grove(p,.0f,1.6f,3.3f,1.5f,3,&m);U(a*.85f,m);}
 {V k=sub(p,v(-.10f,.04f,2.5f));k=ry(k,3.05f);f h=man(k,T,.55f,.03f,&m);U(h,m);}*o=id;return d;}
static f m_koster(V p,int*o){f d=1e9;int id=0,m;U(snowg(p)*.8f,SNOW);
 for(int i=0;i<5;i++){static const f X[]={-3.6f,-2.45f,-.78f,.80f,3.3f};V c=sub(p,v(X[i],0,-2.4f-1.0f*h2(i,5)));f b=birch(c,4.4f,.19f,i*5+2,&m);U(b*.85f,m);}
 {V c=sub(p,v(0,.05f,.35f));for(int i=0;i<4;i++){f a=i*1.571f+.4f;U(cap(c,v(.42f*sinf(a),.03f,.36f*cosf(a)),v(-.05f*sinf(a),.42f,-.05f*cosf(a)),.065f,.05f),DARK);}for(int i=0;i<5;i++){f a=i*1.257f;f hh=.72f+.20f*sinf(T*2+i*2.1f)+(i==0?.55f:0);V e=sub(c,v(.17f*sinf(a)*(i?1:0),.14f,.14f*cosf(a)*(i?1:0)));f w=.24f*(1-cl(e.y/hh,0,1))+.012f;e.x+=.06f*sinf(e.y*7-T*2+i);U(fmaxf((hypotf(e.x,e.z)-w)*.6f,fmaxf(e.y-hh,-e.y)),LIT);}}
 for(int s=-1;s<=1;s+=2){V c=sub(p,v(s*1.55f,.24f,.0f));c=ry(c,s*.35f);U(fmaxf(hypotf(c.y,c.z)-.22f,fabsf(c.x)-.62f),BIRCHM);}
 {V k=sub(p,v(-1.45f,.24f+.02f*fabsf(sinf(T)),.10f));k=ry(k,.95f);f h=body(mul(k,1/1.75f),12,0,0,&m)*1.75f;U(h,m);}
 {V k=sub(p,v(1.55f,.10f,.10f));k=ry(k,-.95f);f h=body(mul(k,1/1.55f),0,0,0,&m)*1.55f;U(h,m);}*o=id;return d;}
static f rider(V p,int*o){return 0;}
static f m_plechi(V p,int*o){f d=1e9;int id=0,m;U(p.y*.9f,SNOW);{V q=v(p.x,p.y,p.z-T/6.28318f*3.4f+3.4f);f a=grove(q,.0f,6.8f,3.4f,1.5f,5,&m);U(a*.85f,m);}
 {V k=sub(p,v(.0f,.03f,1.6f));k=ry(k,.22f);f h=man(k,T*2,.55f,.06f,&m);U(h,m);f bob=.03f*.55f*cosf(4*T);V b=sub(k,v(0,1.34f+bob,-.02f));f r=body(mul(b,1/1.28f),12,0,0,&m)*1.28f;r=fmaxf(r,.34f-b.y+.0f);U(r,m);
  for(int s=-1;s<=1;s+=2)U(cap(k,v(s*.17f,1.72f+bob,.02f),v(s*.17f,1.38f+bob,.24f),.075f,.06f),DARK);}*o=id;return d;}
static f petal(V c){c.y*=1;f k=ell(c,v(.14f,.035f,.10f));return k;}
static f m_lep(V p,int*o){f d=1e9;int id=0,m;U(snowg(p)*.8f,SNOW);{f a=grove(p,.0f,.6f,3.0f,2.0f,9,&m);U(a*.85f,m);}
 for(int i=0;i<15;i++){f z=3.4f-.62f*i-.02f*i*i,x=.42f*sinf(i*.85f)*(1-.03f*i)+.12f*(h2(i,3)-.5f);V c=sub(p,v(x,.10f*fbm(x*.8f,z*.8f)+.035f,z));c=ry(c,i*1.9f);c=rz(c,.25f*sinf(i*3.f)+.10f*sinf(T+i));U(petal(c)*.7f,RED);}
 for(int i=0;i<2;i++){f t=T/6.28318f+i*.5f;t-=floorf(t);V c=sub(p,v(-1.0f+1.9f*t+.3f*sinf(t*9+i),1.9f-1.75f*t,1.2f-1.2f*t));c=rz(c,t*7+i);c=rx(c,t*5);U(petal(c)*.7f,RED);}*o=id;return d;}
static f m_led(V p,int*o){f d=1e9;int id=0,m;f r=hypotf(p.x,p.z);U(p.y-.0f+(r<1.9f?.02f:0),SIL);
 {f a=atan2f(p.x,p.z);f e=r-1.95f-.18f*sinf(a*3+1)-.10f*sinf(a*7);U(fmaxf(p.y-.16f*ss(0,.8f,e)-.04f,-e)*.6f,SNOW);}
 // лицо подо льдом: рисуем его прямо на льду
 {V q=v(p.x+.05f*sinf(p.z*5+T),-p.z+.12f,0);q=mul(q,1/1.02f);f y=q.y,x=q.x;f R=y<-.15f?mix(.60f,.69f,ss(-1.0f,-.15f,y)):.69f*sqrtf(fmaxf(0,1-powf(cl((y+.15f)/1.28f,0,1),2.6f)));f k=fmaxf(fabsf(x)-R,fmaxf(-y-1.0f,y-1.13f));f sl=fmaxf(fabsf(y-.13f+fabsf(x)*.05f)-.06f,fmaxf(fabsf(x)-.56f,.075f-fabsf(x)));k=fmaxf(k,-sl);for(int i=0;i<3;i++)for(int j=0;j<4;j++)k=fmaxf(k,-(hypotf(fabsf(x)-.18f-i*.12f,y+.18f+j*.14f+i*.03f)-.034f));f cr=fabsf(x-.0f)-.018f;k=fmaxf(k,-fmaxf(cr,fmaxf(y+.10f,-y-.9f)));f sh=x*.9f+.18f*y>.34f?1:0;U(fmaxf(k*.6f,fabsf(p.y)-.03f)+(sh>0?.0f:0),FLOUR);
  // ладонь
  V h=v(p.x-1.28f+.0f*sinf(T),-p.z-.15f+.03f*sinf(T),0);h=rz(h,-.25f);f g=box(sub(h,v(0,-.12f,0)),v(.17f,.19f,1),.08f);for(int i=0;i<4;i++)g=fminf(g,cap(h,v(-.13f+.087f*i,.05f,0),v(-.17f+.11f*i,.40f-.06f*fabsf(i-1.4f),0),.045f,.038f));g=fminf(g,cap(h,v(.15f,-.12f,0),v(.33f,.08f,0),.05f,.04f));U(fmaxf(g*.6f,fabsf(p.y)-.03f),FLOUR);}
 // трещины
 {f g=1e9;for(int i=0;i<5;i++){f a=i*1.257f+.5f;V e=v(p.x,0,p.z);f u=e.x*sinf(a)+e.z*cosf(a),w=e.x*cosf(a)-e.z*sinf(a)+.07f*sinf(u*9+i);if(u>.95f)g=fminf(g,fabsf(w)-.014f);}U(fmaxf(g,fabsf(p.y)-.035f)*.6f,FLOUR);}*o=id;return d;}
static f m_kray(V p,int*o){f d=1e9;int id=0,m;f g=p.y-.10f*fbm(p.x*.8f,p.z*.8f)+.5f*ss(-1.2f,-6,p.z)+1.4f*ss(-8,-20,p.z);U(g*.7f,SNOW);
 for(int i=0;i<4;i++){static const f X[]={-2.6f,-3.5f,3.1f,4.1f},Z[]={.6f,-1.0f,.2f,-1.3f};V c=sub(p,v(X[i],0,Z[i]));f b=birch(c,4.4f,.20f,i*9+3,&m);U(b*.85f,m);}
 {V k=sub(p,v(-1.05f,.04f,1.9f));k=ry(k,2.75f);f h=man(k,0,0,-.03f,&m);U(h,m);}
 // столица на горизонте
 for(int i=0;i<9;i++){static const f HH[]={.9f,1.7f,.8f,2.2f,1.2f,4.6f,2.9f,1.0f,1.9f};f x=-6.6f+1.7f*i;f H=HH[i];V c=sub(p,v(x*1.1f+6.0f,-1.2f,-31-1.5f*h2(i,3)));f w=i==5?.62f:.34f+.22f*h2(i,2);U(box(sub(c,v(0,H*.75f,0)),v(w,H*.75f+.6f,w),0),FIG);if(i&1){V q=sub(c,v(0,H*1.5f+.6f,0));f co=(hypotf(q.x,q.z)*1.9f+q.y-1.9f)*.42f;U(fmaxf(co,-q.y),FIG);U(cap(q,v(0,1.7f,0),v(0,2.6f,0),.05f,.04f),FIG);}else{f mm=c.x*1.7f;mm-=floorf(mm);U(box(sub(c,v(0,H*1.5f+.75f,0)),v(w+.06f,mm<.5f?.22f:.05f,w),0),FIG);}}
 U(box(sub(p,v(6.2f,-1.0f,-30)),v(8.9f,1.2f,.4f),0),FIG);*o=id;return d;}
static f m_krug(V p,int*o){f d=1e9;int id=0,m;f r=hypotf(p.x,p.z);f g=p.y+.09f*ss(.34f,.12f,fabsf(r-2.1f));U(g*.7f,SNOW);
 {f a=atan2f(p.x,p.z)*21/6.28318f*1.0f;f q=a-roundf(a);int j=(int)roundf(a);f rr=r-2.1f-(j&1?.15f:-.15f);f k=hypotf(q*6.28318f*2.1f/21*1.0f,rr*1.6f)-.13f;U(fmaxf(k*.6f,fabsf(p.y+.05f)-.09f),HOLE);}
 {f a=-T;V k=sub(p,v(2.1f*sinf(a),-.02f,2.1f*cosf(a)));k=ry(k,-(a-1.571f)*-1.f);k=ry(k,0);f h=body(mul(k,1/1.35f),13,T*4,1,&m)*1.35f;U(h,m);}
 {f b=birch(p,4.0f,.24f,77,&m);U(b*.85f,m);}
 for(int i=0;i<7;i++){f a=i*.898f+.3f;V c=sub(p,v(4.0f*sinf(a),0,3.9f*cosf(a)-.4f));if(c.z+p.z*0>9)continue;if(3.9f*cosf(a)>1.4f)continue;f b=birch(c,3.7f,.17f,i*3+11,&m);U(b*.85f,m);}*o=id;return d;}
static f m_brb(V p,int*o){f d=1e9;int id=0,m;U(snowg(p)*.8f,SNOW);{f a=grove(p,.0f,1.2f,3.3f,1.6f,21,&m);U(a*.85f,m);}
 {V k=sub(p,v(.10f,.05f,.4f));k=ry(k,.10f+.05f*sinf(T));f h=body(mul(k,1/2.2f),12,0,0,&m)*2.2f;U(h,m);for(int s=-1;s<=1;s+=2){f bt=.22f*fmaxf(0,sinf(T*3+(s>0?0:3.14f)));V a=v(s*.56f,.78f+bt*.6f,.42f),b=v(s*.10f+.05f,.80f+bt*.25f,.86f);U(cap(k,a,b,.028f,.026f),WOOD);U(len(sub(k,a))-.095f,SKIN);}}*o=id;return d;}

static f town(V p,f w,f h,f dp,f rh,int kind,int*o){f d=1e9;int id=0;V c=sub(p,v(0,0,-dp)); // дом щипцом к улице
 f top;if(kind==0)top=h+rh*(1-fabsf(p.x)/w);else if(kind==1)top=h+rh*(1-floorf(fabsf(p.x)/w*4+.35f)/4.f);else top=h+.35f;
 U(fmaxf(fmaxf(fabsf(p.x)-w,fabsf(p.z+.10f)-.10f),fmaxf(p.y-top,-p.y))*(kind==2?1:.75f),WALL);U(box(sub(c,v(0,h*.5f,0)),v(w-.02f,h*.5f,dp),.01f),WALL);
 if(kind<2){f k=rh/w;f a=(fabsf(c.x)*k+c.y-h-rh+.18f)/sqrtf(1+k*k);U(fmaxf(fmaxf(a,fabsf(c.z)-dp),h-.06f-c.y)-.03f*((c.y*5)-floorf(c.y*5)),ROOF);}else{V r=v(c.z,c.y,c.x);f rf=roof(r,dp+.10f,h-.02f,w,rh);U(rf*.7f-.02f*((c.y*5)-floorf(c.y*5)),ROOF);}
 U(box(sub(p,v(0,h*.52f,.02f)),v(w+.05f,.05f,.06f),.01f),STONE);
 *o=id;return d;}
static f dw(V p,f x,f w,f h,int*id,f d){V q=sub(p,v(x,h*.5f,0));f a=box(q,v(w,h*.5f,.05f),.02f);if(a<d){d=a;*id=DOOR;}f b=fmaxf(box(q,v(w+.09f,h*.5f+.09f,.08f),.02f),-box(q,v(w-.02f,h*.5f-.02f,.4f),0));if(b<d){d=b;*id=STONE;}return d;}
static f plate(V p){return fminf(cylY(p,.13f,.02f),cylY(sub(p,v(.19f,.05f,-.05f)),.045f,.07f));}

static f winm(V p,f x,f y,int*id,f d){V q=sub(p,v(x,y,0));f a=box(q,v(.28f,.34f,.04f),0);if(a<d){d=a;*id=SIL;}f b=fmaxf(box(q,v(.35f,.41f,.06f),.01f),-fmaxf(fabsf(fabsf(q.x)-.145f)-.115f,fabsf(fabsf(q.y)-.17f)-.14f));if(b<d){d=b;*id=SNOW;}return d;}
static f m_gorod(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);
 for(int s=-1;s<=1;s+=2)for(int j=0;j<4;j++){V c=sub(p,v(s*3.0f,0,1.2f-3.0f*j));V q=s<0?v(-c.z,c.y,c.x):v(c.z,c.y,-c.x);if(fabsf(q.x)>2.6f){U(fabsf(q.x)-1.6f,id);continue;}f h=2.6f+.7f*h2(j,s+4);f a=town(q,1.42f,h,1.2f,1.25f,(j+(s>0))&1,&m);U(a,m==ROOF?WOOD:m);f dd=d;int ii=id;dd=winm(q,-.75f,h-.55f,&ii,dd);dd=winm(q,.75f,h-.55f,&ii,dd);dd=winm(q,-.75f,1.0f,&ii,dd);d=dd;id=ii;U(box(sub(q,v(.62f,.62f,0)),v(.32f,.62f,.05f),.02f),DOOR);}
 {V c=sub(p,v(.75f,0,-1.3f));U(box(sub(c,v(0,.72f,0)),v(.55f,.05f,2.1f),.02f),SNOW);U(box(sub(c,v(0,.55f,2.08f)),v(.53f,.16f,.02f),0),SNOW);for(int s=-1;s<=1;s+=2)U(box(sub(c,v(s*.45f,.35f,1.95f)),v(.05f,.36f,.05f),0),WOOD);for(int i=0;i<4;i++)for(int s=-1;s<=1;s+=2){V e=sub(c,v(s*.30f,.79f,1.6f-1.05f*i));U(cylY(e,.15f,.02f),DARK);U(cylY(sub(e,v(0,.09f,-.28f)),.055f,.08f),DARK);V q=sub(c,v(s*.95f,0,1.6f-1.05f*i));U(box(sub(q,v(0,.42f,0)),v(.20f,.03f,.20f),0),WOOD);U(box(sub(q,v(s*.19f,.72f,0)),v(.025f,.30f,.20f),0),WOOD);U(box(sub(q,v(0,.2f,.17f)),v(.18f,.2f,.02f),0),WOOD);}}
 {V k=sub(p,v(-.85f,.02f,3.1f));k=ry(k,3.0f);f h=man(k,T,.55f,.03f,&m);U(h,m);}
 {V c=sub(p,v(.1f,0,-13));U(box(sub(c,v(0,3.6f,0)),v(.9f,3.6f,.9f),0),FIG);V q=sub(c,v(0,7.2f,0));f co=(hypotf(q.x,q.z)*1.9f+q.y-2.6f)*.42f;U(fmaxf(co,-q.y),FIG);for(int s=-1;s<=1;s+=2){U(box(sub(c,v(s*2.0f,2.2f,0)),v(.6f,2.2f,.6f),0),FIG);V e=sub(c,v(s*2.0f,4.4f,0));f c2=(hypotf(e.x,e.z)*1.9f+e.y-1.7f)*.42f;U(fmaxf(c2,-e.y),FIG);}}*o=id;return d;}
static f m_stol(V p,int*o){f d=1e9;int id=0,m;U(p.y+.02f,GROUND);U(p.z+2.4f,WALL);
 {V c=sub(p,v(0,0,.35f));U(box(sub(c,v(0,.92f,0)),v(2.0f,.06f,.70f),.02f),SNOW);U(box(sub(c,v(0,.72f+.02f*sinf(c.x*8),.70f)),v(1.98f,.20f,.02f),0),SNOW);for(int s=-1;s<=1;s+=2)U(box(sub(c,v(s*1.75f,.35f,.45f)),v(.07f,.4f,.07f),0),WOOD);for(int i=0;i<5;i++){V e=sub(c,v(-1.5f+.75f*i,1.0f,.30f));U(cylY(e,.17f,.02f),DARK);U(cylY(sub(e,v(0,.015f,0)),.12f,.02f),SNOW);}U(ell(sub(c,v(0,1.08f,-.12f)),v(.30f,.17f,.18f)),CRUST);}
 static const int K[]={18,5,15,19,3};static const f X[]={-1.75f,-.90f,.0f,.88f,1.65f};for(int i=0;i<5;i++){V k=sub(p,v(X[i],i>2?.42f:.10f,-.70f+.0f*i+(i==0||i==4?.25f:0)));k=ry(k,-X[i]*.16f+.10f*sinf(T+i*1.3f));f s=i>2?1.75f:1.55f;f h=body(mul(k,1/s),K[i],0,0,&m)*s;U(h,m);}
 {V c=sub(p,v(0,3.35f,-.2f));U(cap(c,v(0,.12f,0),v(0,2,0),.02f,.02f),METAL);f k2=fmaxf(fabsf(hypotf(c.x,c.z)-.34f+.35f*c.y)-.03f,fabsf(c.y)-.16f);U(k2*.7f,METAL);U(len(sub(c,v(0,-.10f,0)))-.12f,LIT);}
 for(int s=-1;s<=1;s+=2){V q=sub(p,v(s*1.55f,2.65f,-2.35f));U(box(q,v(.42f,.42f,.04f),0),SIL);U(fmaxf(box(q,v(.52f,.52f,.08f),.01f),-fmaxf(fabsf(fabsf(q.x)-.21f)-.17f,fabsf(fabsf(q.y)-.21f)-.17f)),WOOD);}*o=id;return d;}
static f m_lico(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);{f z=p.z+2.0f;f x=p.x-2.6f*roundf(p.x/2.6f);U(p.z+2.9f,WALL);U(fmaxf(hypotf(x-1.3f*(x>0?1:-1),z)-.20f,-9),STONE);U(fmaxf(box(v(x,p.y-1.75f,p.z+2.75f),v(.80f,1.55f,.10f),.02f),-box(v(x,p.y-1.75f,p.z+2.7f),v(.68f,1.42f,.4f),0)),METAL);}
 {V k=sub(p,v(-1.05f,0,.3f));k=ry(k,1.05f);f h=body(mul(k,1/1.95f),0,0,0,&m)*1.95f;U(h,m);}
 {V k=sub(p,v(1.05f,0,.3f));k=ry(k,-1.00f+.03f*sinf(T));f h=body(mul(k,1/1.95f),20,0,0,&m)*1.95f;U(h,m);}*o=id;return d;}
static f m_klyat(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);U(p.z+3.0f,WALL);for(int s=-1;s<=1;s+=2)U(hypotf(p.x-s*2.9f,p.z+1.6f)-.30f,STONE);
 for(int i=0;i<2;i++)U(box(sub(p,v(1.35f,.10f+.18f*i,-.35f-.3f*i)),v(1.5f-.1f*i,.10f,1.1f-.3f*i),.01f),STONE);
 {V k=sub(p,v(1.45f,.38f,-.45f));k=ry(k,-.75f);f h=body(mul(k,1/1.70f),10,0,0,&m)*1.70f;if(h<d){d=h;id=m;if(m==PAT){GK=0;GU=atan2f(k.x,k.z)*4;GV=k.y*3;}}}
 {V k=sub(p,v(.45f,.20f,.30f));k=ry(k,-.55f);f h=body(mul(k,1/1.60f),12,0,0,&m)*1.60f;U(h,m);}
 {V k=sub(p,v(-1.35f,-.42f,.35f));k=ry(k,1.15f);k=rx(k,.10f+.015f*sinf(T));f h=body(mul(k,1/1.70f),20,0,0,&m)*1.70f;h=fmaxf(h,-p.y);U(h,m);U(cap(p,v(-1.0f,.12f,.75f),v(-1.55f,.12f,.55f),.17f,.15f),METAL);}
 {V q=sub(p,v(-.9f,3.0f,-2.95f));f k2=q.y<.5f?fmaxf(fabsf(q.x)-.55f,-q.y-.9f):hypotf(q.x,q.y-.5f)-.55f;U(fmaxf(k2,fabsf(q.z)-.05f),LIT);U(fmaxf(fabsf(k2)-.10f,fabsf(q.z)-.10f),STONE);U(fmaxf(k2,fmaxf(fminf(fabsf(q.x)-.03f,fabsf(q.y)-.03f),fabsf(q.z)-.08f)),HOLE);}*o=id;return d;}
static f m_sneg(V p,int*o){f d=1e9;int id=0,m;f g=p.y-.12f*fbm(p.x*.7f,p.z*.7f)-.9f*ss(-1,-9,p.z);U(g*.7f,SNOW);
 {V k=sub(p,v(-.9f,.04f,1.3f));k=ry(k,1.15f);f h=man(k,T*2,.55f,.14f,&m);U(h,m);V b=sub(k,v(0,1.34f,.05f));f rr=body(mul(b,1/1.28f),12,0,0,&m)*1.28f;rr=fmaxf(rr,.34f-b.y);U(rr,m);}
 for(int i=0;i<7;i++){f x=.4f+1.05f*i+.3f*h2(i,3);V c=sub(p,v(x,.75f+.0f*i,-7.5f-.5f*i));f bb=.03f*sinf(T*2+i);U(fmaxf((hypotf(c.x,c.z)-mix(.26f,.12f,ss(0,1.0f,c.y+bb)))*.7f,fmaxf(c.y-1.05f,-c.y)),FIG);U(len(sub(c,v(0,1.18f+bb,0)))-.16f,FIG);U(cap(c,v(.2f,.2f,0),v(.35f,2.6f,0),.03f,.025f),FIG);if(i%2==0){V e=sub(c,v(.75f,2.3f+.06f*sinf(c.x*5-T*2),0));U(box(e,v(.40f,.26f,.03f),0),FIG);}}
 for(int i=0;i<9;i++){V c=sub(p,v(-1.5f-.55f*i,.05f,1.3f-.10f*i+(i&1?.12f:-.12f)));U(ell(c,v(.14f,.05f,.08f)),SIL);}*o=id;return d;}
static f m_pole(V p,int*o){f d=1e9;int id=0;f g=p.y-.14f*fbm(p.x*.8f,p.z*.8f);U(g*.7f,SNOW);
 {V c=sub(p,v(.35f,.42f,.4f));c=rz(c,1.05f);c=rx(c,.35f);U(cylY(c,.62f,.36f),SKIN);for(int s=-1;s<=1;s+=2)U(cylY(sub(c,v(0,s*.36f,0)),.67f,.055f),DARK);U(cylY(sub(c,v(0,.39f,0)),.58f,.03f),SNOW);f a=atan2f(c.x,c.z)*4/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.645f,.34f),fabsf(fabsf(a)-.25f-c.y*.5f)*.45f-.03f),DARK);}
 {V c=sub(p,v(-1.15f,.30f,.9f));c=rz(c,-.85f);U(cylY(c,.30f,.30f),DARK);U(fmaxf(fabsf(hypotf(c.x,c.z)-.315f)-.02f,fabsf(c.y+.08f)-.07f),SNOW);U(box(sub(c,v(0,-.28f,.26f)),v(.20f,.02f,.14f),.02f),DARK);U(ell(sub(c,v(0,.48f+.0f*T,.12f)),v(.09f,.24f,.09f)),SNOW);}
 for(int s=0;s<2;s++){V a=v(-.25f+.5f*s,.13f,1.55f+.1f*s),b=v(.35f+.6f*s,.13f,1.75f-.45f*s);U(fminf(cap(p,a,b,.035f,.04f),len(sub(p,b))-.075f),WOOD);}*o=id;return d;}
static f flow(V c,f open,int id0,int*o){f d=1e9;int id=0;f rr=hypotf(c.x,c.y),a=atan2f(c.y,c.x);f R=(.40f+.085f*cosf(4*a+.5f))*open;f pet=fmaxf(rr-R,-(rr-.10f));f cut=.030f-fabsf(sinf(2*a+.25f))*rr*.5f;pet=fmaxf(pet,cut);U(fmaxf(pet*.6f,fabsf(c.z-.10f*rr)-.035f),id0);U(fmaxf(rr-.075f,fabsf(c.z)-.05f),HOLE);
 {f y=-c.y;U(fmaxf(fabsf(c.x-.07f*sinf(y*4))-.032f,fmaxf(fmaxf(.38f-y,y-1.25f),fabsf(c.z+.02f)-.03f)),STEM);}for(int s=-1;s<=1;s+=2){V q=rz(sub(c,v(s*.20f,-.72f,0)),s*.9f);U(ell(q,v(.07f,.22f,.03f))*.7f,STEM);}*o=id;return d;}
static f m_tron(V p,int*o){f d=1e9;int id=0,m;U(p.y,GROUND);U(p.z+3.4f,WALL);for(int s=-1;s<=1;s+=2)for(int j=0;j<2;j++)U(hypotf(p.x-s*(2.35f+.35f*j),p.z+.4f+1.6f*j)-.24f,STONE);for(int i=0;i<3;i++)U(box(sub(p,v(0,.10f+.18f*i,-.9f)),v(1.75f-.28f*i,.10f,1.35f-.26f*i),.01f),STONE);
 {V c=sub(p,v(0,.55f,-1.15f));U(box(sub(c,v(0,.42f,.10f)),v(.62f,.12f,.48f),.03f),SNOW);U(box(sub(c,v(0,.15f,.10f)),v(.58f,.20f,.44f),.02f),STONE);f top=2.35f+.35f*fabsf(cosf(c.x*4.2f));U(fmaxf(box(sub(c,v(0,1.4f,-.38f)),v(.66f,1.5f,.10f),.03f),(c.y-top)*.7f),STONE);U(fmaxf(box(sub(c,v(0,1.35f,-.27f)),v(.46f,.85f,.03f),.02f),-9),SIL);for(int s=-1;s<=1;s+=2){U(box(sub(c,v(s*.60f,.72f,.08f)),v(.09f,.07f,.46f),.02f),STONE);U(len(sub(c,v(s*.60f,.80f,.50f)))-.13f,METAL);U(len(sub(c,v(s*.60f,2.95f,-.38f)))-.13f,METAL);}
  V q=sub(c,v(0,1.62f,.12f));q=rz(q,.06f*sinf(T));f k=flow(mul(q,1/.86f),1,RED,&m)*.86f;U(k,m);}
 {V c=sub(p,v(-1.7f,3.9f,-3.35f));U(fmaxf(hypotf(c.x,c.y)-.62f,fabsf(c.z)-.05f),LIT);U(fmaxf(fabsf(hypotf(c.x,c.y)-.68f)-.09f,fabsf(c.z)-.10f),STONE);U(fmaxf(hypotf(c.x,c.y)-.62f,fmaxf(fminf(fabsf(c.x),fabsf(c.y))-.03f,fabsf(c.z)-.09f)),HOLE);}*o=id;return d;}
static f m_cher(V p,int*o){f d=1e9;int id=0,m;f op=mix(1.05f,.86f,PP);{V q=sub(p,v(0,.72f,0));q=rz(q,-.10f+.03f*sinf(T));f k=flow(mul(q,1/1.45f),op,SIL,&m)*1.45f;U(k,m);}
 {V c=sub(p,v(.05f,-1.05f,.05f));c=rz(c,.10f);U(box(c,v(.42f,.40f,.26f),.16f),METAL);for(int i=0;i<4;i++){f y=.27f-.20f*i;U(cap(c,v(-.36f,y,.20f),v(.20f,y-.02f,.36f),.105f,.10f),METAL);U(cap(c,v(.20f,y-.02f,.36f),v(.40f,y,.12f),.10f,.09f),METAL);U(len(sub(c,v(-.10f,y,.36f)))-.095f,METAL);}U(cap(c,v(-.34f,.30f,.10f),v(-.12f,.58f,.24f),.12f,.10f),METAL);U(cap(c,v(.05f,-.45f,-.05f),v(.25f,-2.0f,-.3f),.34f,.46f),METAL);U(fmaxf(fabsf(hypotf(c.x-.05f,c.z)-.42f)-.05f,fabsf(c.y+.50f)-.07f),DARK);}
 for(int i=0;i<4;i++){f t=PP*1.2f+i*.27f;t-=floorf(t);V c=sub(p,v(-.75f+.5f*i+.18f*sinf(t*7+i),.75f-2.3f*t,.35f));c=rz(c,t*6+i);c=rx(c,t*4);U(ell(c,v(.13f,.17f,.03f))*.6f,SIL);}*o=id;return d;}

static f sbar(V c,int up,int*o){f d=1e9;int id=0;U(fmaxf(cylY(c,.62f,.36f),-cylY(sub(c,v(.04f,.4f,0)),.34f,.34f)),SKIN);for(int s=-1;s<=1;s+=2)U(fmaxf(cylY(sub(c,v(0,s*.36f,0)),.67f,.055f),-cylY(sub(c,v(0,.4f,0)),.56f,.30f)),DARK);{V q=sub(c,v(0,.37f,0));f rr=hypotf(q.x,q.z),a=atan2f(q.x,q.z);f hole=rr-.30f-.10f*cosf(a*5+1);U(fmaxf(fmaxf(rr-.58f,fabsf(q.y)-.02f),-hole*.6f),APRON);U(cylY(sub(c,v(0,.22f,0)),.50f,.02f),SIL);}f a=atan2f(c.x,c.z)*4/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.645f,.34f),fabsf(fabsf(a)-.25f-c.y*.5f)*.45f-.03f),DARK);*o=id;return d;}
static f sknight(V p,int*o){f d=1e9;int id=0,m;U(len(sub(p,v(0,.42f,0)))-.56f,APRON);U(len(sub(p,v(0,1.15f,0)))-.41f,APRON);U(len(sub(p,v(0,1.68f,0)))-.28f,APRON);V q=sub(p,v(0,1.76f,0));U(fmaxf(hypotf(q.x,q.z)-.31f,fabsf(q.y-.12f)-.19f),METAL);U(cylY(sub(q,v(0,-.06f,0)),.37f,.03f),METAL);for(int s=-1;s<=1;s+=2){U(len(sub(p,v(s*.10f,1.63f,.27f)))-.045f,SIL);U(cap(p,v(s*.32f,1.2f,.05f),v(s*.92f,s>0?1.5f:1.35f,.15f),.035f,.022f),WOOD);}U(cap(p,v(.90f,.0f,.2f),v(.95f,2.2f,.12f),.03f,.022f),WOOD);for(int i=0;i<3;i++)U(len(sub(p,v(0,1.32f-.2f*i,.40f)))-.045f,SIL);(void)m;*o=id;return d;}
static f snowf(V p){return (p.y-.12f*fbm(p.x*.7f,p.z*.7f))*.8f;}
static f who(V p,int k,f sc,f a,f y,int*o){V q=ry(p,a);q.y-=y;f h=body(mul(q,1/sc),k,0,0,o)*sc;if(k==10&&*o==PAT){GK=0;GU=atan2f(q.x,q.z)*4;GV=q.y/sc*5;}return h;}
static f m_lager(V p,int*o){f d=1e9;int id=0,m;U((p.y-.12f*fbm(p.x*.7f,p.z*.7f)-.5f*ss(-2,-9,p.z))*.8f,SNOW);
 {V c=sub(p,v(1.45f,0,-1.1f));f k2=(fabsf(c.x)*1.55f+c.y-2.0f)/1.84f+.02f*sinf(c.z*7);U(fmaxf(fmaxf(k2,fabsf(c.z)-1.0f),-c.y),APRON);U(fmaxf(fmaxf(fabsf(c.x)*2.6f+c.y-1.4f,-c.y)*.36f,fabsf(c.z-1.02f)-.03f),SIL);for(int i=0;i<4;i++)U(fmaxf(k2-.012f,fabsf(c.z+.8f-.5f*i)-.02f),DARK);for(int s=-1;s<=1;s+=2)U(cap(c,v(s*1.28f,0,1.05f),v(-s*.12f,2.14f,1.05f),.045f,.04f),WOOD);}
 {V c=sub(p,v(-.55f,0,-.9f));U(cap(c,v(0,0,0),v(0,4.3f,0),.05f,.04f),WOOD);U(len(sub(c,v(0,4.36f,0)))-.09f,METAL);U(cap(c,v(0,4.0f,0),v(1.2f,4.0f,0),.03f,.03f),WOOD);f wv=.08f*sinf(c.x*4-T+c.y*2);V e=sub(c,v(.60f,3.1f,wv));f b=box(e,v(.56f,.86f,.02f),0);b=fmaxf(b,-e.y-.62f-.20f*sinf(c.x*13));b=fmaxf(b,.14f-hypotf(e.x-.2f,e.y+.15f));f rr=hypotf(e.x,e.y-.15f),a=atan2f(e.y-.15f,e.x);int dk=rr<.27f+.06f*cosf(4*a+.5f)&&rr>.07f&&fabsf(sinf(2*a+.25f))*rr>.03f;U(b*.7f,dk?SIL:APRON);}
 {V k=sub(p,v(-1.42f,.06f,1.6f));k=ry(k,2.75f);f h=man(k,T,.0f,.03f,&m);U(h,m);}
 for(int i=0;i<6;i++){V c=sub(p,v(-3.2f+1.25f*i,.35f+.1f*h2(i,4),-10.f-1.2f*h2(i,2)));U(cap(c,v(0,0,0),v(0,1.7f,0),.035f,.03f),FIG);V e=sub(c,v(.30f,1.45f+.05f*sinf(c.x*6-T+i),0));U(fmaxf(box(e,v(.30f,.20f,.03f),0),e.x*.6f+fabsf(e.y)-.24f),FIG);}*o=id;return d;}
static f sold(V p,int fl,f ph,int*o){f d=1e9;int id=0;f bb=.03f*sinf(T*2+ph);V c=p;U(fmaxf((hypotf(c.x,c.z)-mix(.30f,.15f,ss(0,1.15f,c.y+bb)))*.7f,fmaxf(c.y-1.2f,-c.y)),FIG);U(len(sub(c,v(0,1.36f+bb,0)))-.18f,FIG);U(cylY(sub(c,v(0,1.40f+bb,0)),.26f,.02f),FIG);U(cap(c,v(.24f,.2f,0),v(.30f,2.9f,0),.03f,.022f),FIG);if(fl){V e=sub(c,v(.80f,2.55f+.07f*sinf(c.x*5-T*2+ph),0));U(box(e,v(.52f,.30f,.03f),0),FIG);}*o=id;return d;}
static f m_flagi(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);
 for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){V c=sub(p,v(s*(1.0f+.80f*i),0,-1.0f-.35f*i+(s>0?.4f:0)));c=v(c.x*s*-1.f,c.y,c.z);if(fabsf(c.x)>1.7f||fabsf(c.z)>.7f){U(fmaxf(fabsf(c.x)-1.45f,fabsf(c.z)-.45f),id);continue;}c.z=c.z;f h=sold(mul(c,1/1.15f),i%2==1,i*1.3f+s,&m)*1.15f;U(h,m);}
 {V c=sub(p,v(-.2f,.05f,1.7f));c=ry(c,.5f);U(ell(c,v(.75f,.10f,.30f)),APRON);U(cap(c,v(-.9f,.10f,0),v(1.0f,.16f,.05f),.03f,.03f),WOOD);V e=sub(c,v(.45f,.17f+.03f*sinf(c.x*8),.05f));U(box(e,v(.42f,.02f,.28f),0),SIL);}*o=id;return d;}
static f m_snegov(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(.75f,.05f,0));c=ry(c,-.25f);f h=sknight(mul(c,1/1.25f),&m)*1.25f;U(h,m);}
 {V c=sub(p,v(-.75f,.05f,.45f));f h=who(c,12,1.75f,.75f,.03f*fabsf(sinf(T)),&m);U(h,m);}for(int i=0;i<5;i++){V c=sub(p,v(-.4f+.32f*i,.09f,1.25f+.18f*h2(i,2)));U(len(c)-.10f-.03f*h2(i,5),APRON);}*o=id;return d;}
static f m_uhod(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(1.55f,.02f,1.6f));c=ry(c,.55f);f h=sknight(mul(c,1/1.05f),&m)*1.05f;U(h,m);}
 {V c=sub(p,v(-.55f,.06f,-1.9f));f h=who(c,12,1.75f,3.14159f+.12f,.05f*fabsf(sinf(T)),&m);U(h,m);}for(int i=0;i<9;i++){V c=sub(p,v(.75f-.15f*i+(i&1?.10f:-.10f),.08f,2.6f-.50f*i));U(ell(c,v(.075f,.05f,.13f)),SIL);}*o=id;return d;}
static f m_cvet(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(.0f,.36f,.1f));c=rz(c,-.20f);c=rx(c,.42f);f h=sbar(c,1,&m);U(h,m);}
 {V q=sub(p,v(.03f,2.12f,.12f));q=rz(q,.05f*sinf(T)+.04f);f k=flow(mul(q,1/1.12f),1.12f,RED,&m)*1.12f;U(k,m);}
 for(int s=0;s<2;s++){V a=v(-1.35f+.35f*s,.13f,1.0f+.25f*s),b=v(-.70f+.1f*s,.15f,1.45f-.55f*s);U(fminf(cap(p,a,b,.035f,.04f),len(sub(p,b))-.075f),WOOD);}
 {V c=sub(p,v(1.15f,.17f,.95f));c=rz(c,1.2f);U(cylY(c,.22f,.22f),DARK);U(fmaxf(fabsf(hypotf(c.x,c.z)-.235f)-.02f,fabsf(c.y+.06f)-.05f),APRON);}*o=id;return d;}
static f m_troe(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-1.75f,.05f,-.2f));f h=who(c,1,1.65f,.95f,0,&m);U(h,m);}{V c=sub(p,v(1.75f,.05f,-.2f));f h=who(c,10,1.65f,-.95f,0,&m);U(h,m);}
 {V k=sub(p,v(-.05f,.03f,-1.7f));f h=who(k,20,1.75f,.0f,0,&m);U(h,m);}{V c=sub(p,v(0,.17f,.75f));c=rz(c,-.2f);c=rx(c,.42f);f h=sbar(mul(c,1/.42f),1,&m)*.42f;U(h,m);V q=sub(p,v(.02f,.96f,.76f));q=rz(q,.06f*sinf(T));f k=flow(mul(q,1/.56f),1.1f,RED,&m)*.56f;U(k,m);}*o=id;return d;}
static f m_mirk(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V k=sub(p,v(-.85f,-.38f,.15f));k=ry(k,1.0f);k=rx(k,.12f+.012f*sinf(T));f h=body(mul(k,1/1.85f),20,0,0,&m)*1.85f;h=fmaxf(h,-p.y);U(h,m);U(cap(p,v(-.45f,.14f,.65f),v(-1.05f,.14f,.40f),.18f,.16f),METAL);}
 {V c=sub(p,v(.80f,.05f,.25f));f h=who(c,12,2.0f,-.95f,.02f*sinf(T),&m);U(h,m);}*o=id;return d;}
static f m_dar(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-.05f,-.35f,0));f h=who(c,10,2.35f,.28f,0,&m);U(h,m);}
 {V q=sub(p,v(.52f,1.62f,1.15f));q=rz(q,-.10f+.04f*sinf(T));f k=flow(mul(q,1/.78f),1.12f,RED,&m)*.78f;U(k,m);}for(int s=-1;s<=1;s+=2)U(len(sub(p,v(.55f+s*.10f,.92f,1.12f)))-.15f,SKIN);U(cap(p,v(-.55f,1.45f,.45f),v(.42f,.90f,1.05f),.15f,.12f),SIL);U(cap(p,v(.75f,1.45f,.30f),v(.68f,.90f,1.05f),.15f,.12f),SIL);
 {V k=sub(p,v(-1.95f,.03f,-2.0f));f h=who(k,20,1.6f,.5f,0,&m);U(h,m);}*o=id;return d;}
static f m_stup(V p,int*o){f d=1e9;int id=0,m;{f rr=hypotf(p.x,p.z);f b=fmaxf(ell(sub(p,v(0,.25f,0)),v(1.18f,1.05f,1.18f)),p.y-.55f);b=fmaxf(b,-ell(sub(p,v(0,.62f,0)),v(.98f,.72f,.98f)));U(b*.8f,STONE);U(fmaxf(fabsf(rr-1.09f)-.11f,fabsf(p.y-.55f)-.07f),STONE);U(cylY(sub(p,v(0,-.85f,0)),.75f,.12f),STONE);}
 for(int i=0;i<7;i++){f a=i*2.4f,r=.22f+.09f*i;V c=sub(p,v(r*cosf(a)*.8f,.12f+.035f*i,r*sinf(a)*.8f));c=ry(c,a+.12f*sinf(T));c=rx(c,.4f);U(ell(c,v(.24f,.05f,.17f))*.5f,RED);}
 {f a=.10f*sinf(T);V q=sub(p,v(.25f+.15f*cosf(T),.18f,.1f*sinf(T)));q=rz(q,-.42f+a*.3f);U(cap(q,v(0,.05f,0),v(0,1.9f,0),.17f,.11f),WOOD);U(ell(sub(q,v(0,.05f,0)),v(.21f,.20f,.21f)),WOOD);V c=sub(q,v(0,1.35f,0));for(int i=0;i<4;i++)U(hypotf(hypotf(c.x,c.z)-.16f,c.y-.19f+.125f*i)-.075f,SKIN);U(cap(c,v(.15f,.0f,-.1f),v(1.5f,.35f,-1.0f),.20f,.36f),CLOTH);}
 {V c=sub(p,v(-1.15f,.25f,.35f));for(int i=0;i<4;i++)U(cap(c,v(-.02f,.10f-.13f*i,.10f),v(.12f+.02f*i,.12f-.14f*i,.36f-.03f*i),.075f,.065f),SKIN);U(cap(c,v(-.05f,-.08f,.05f),v(-1.3f,.0f,-.7f),.22f,.36f),CLOTH);}(void)m;*o=id;return d;}
static f m_rost(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-.85f,.20f,2.2f));c=rz(c,-.20f);c=rx(c,.42f);f h=sbar(mul(c,1/.66f),1,&m)*.66f;U(h,m);V q=sub(p,v(-.82f,1.42f,2.22f));q=rz(q,.06f*sinf(T));f k=flow(mul(q,1/.86f),1.1f,RED,&m)*.86f;U(k,m);}
 {V c=sub(p,v(.35f,.06f,-4.6f));f h=who(c,0,1.7f,3.14159f,.03f*fabsf(sinf(T)),&m);U(h,m);}{V c=sub(p,v(2.05f,.06f,-4.8f));f h=who(c,10,1.6f,3.0f,.02f*fabsf(sinf(T+2)),&m);U(h,m);}
 for(int s=0;s<2;s++)for(int i=0;i<6;i++){V c=sub(p,v(-.25f+.95f*s+(.10f+.14f*s)*i+(i&1?.09f:-.09f),.08f,2.0f-.85f*i));U(ell(c,v(.07f,.05f,.13f)),SIL);}*o=id;return d;}
static f m_shagi(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V k=sub(p,v(-.75f,.05f,1.3f));k=ry(k,.15f);f h=body(mul(k,1/1.95f),0,T,1,&m)*1.95f;U(h,m);}{V c=sub(p,v(1.35f,.06f,-3.6f));f h=who(c,10,1.7f,-.2f,0,&m);U(h,m);}
 for(int i=0;i<7;i++){V c=sub(p,v(1.15f-.26f*i+(i&1?.10f:-.10f),.08f,-2.9f+.62f*i));U(ell(c,v(.075f,.05f,.13f)),SIL);}*o=id;return d;}

static f hut(V p,f w,f h,f dp,int*o){f d=1e9;int id=0;U(box(sub(p,v(0,h*.5f,-dp)),v(w,h*.5f,dp),.02f),WALL);{V c=sub(p,v(0,0,-dp));U(roof(c,w+.16f,h-.04f,dp+.14f,w*.95f)*.7f-.02f*((c.y*5)-floorf(c.y*5)),ROOF);}U(box(sub(p,v(-w*.35f,.48f,.02f)),v(.24f,.48f,.05f),.02f),DOOR);{V q=sub(p,v(w*.42f,h*.55f,.02f));U(box(q,v(.22f,.22f,.04f),0),LIT);U(fmaxf(box(q,v(.29f,.29f,.06f),.01f),-fmaxf(fabsf(fabsf(q.x)-.11f)-.085f,fabsf(fabsf(q.y)-.11f)-.085f)),WOOD);}U(box(sub(p,v(w*.45f,h+w*.75f,-dp)),v(.12f,.38f,.12f),0),STONE);*o=id;return d;}
static f tree(V p,int*o){f d=1e9;int id=0;U(cap(p,v(0,0,0),v(.05f,1.6f,0),.14f,.10f),WOOD);for(int i=0;i<6;i++){f a=i*1.1f;V c=sub(p,v(.62f*cosf(a)*(i<5),1.95f+.35f*sinf(a*1.7f)+(i==5?.55f:0),.35f*sinf(a)));U((len(c)-.58f-.05f*sinf(c.x*11)*sinf(c.y*11+i)*sinf(c.z*11))*.8f,LEAF);}*o=id;return d;}
static f buck(V p,int*o){f d=1e9;int id=0;f w=.24f+.16f*p.y;f k=fmaxf(hypotf(p.x,p.z)-w,fabsf(p.y-.27f)-.27f);k=fmaxf(k,-fmaxf(hypotf(p.x,p.z)-w+.05f,.12f-p.y));U(k*.8f,WOOD);for(int i=0;i<2;i++)U(fmaxf(fabsf(hypotf(p.x,p.z)-w-.01f)-.015f,fabsf(p.y-.12f-.30f*i)-.03f),METAL);*o=id;return d;}
static f m_nebo(V p,int*o){f d=1e9;int id=0,m;f g=(p.y+.16f*(p.x*p.x*.18f+p.z*p.z*.05f)-.10f*fbm(p.x*.7f,p.z*.7f))*.8f;U(g,SNOW);
 {V c=sub(p,v(.25f,.02f,.6f));c=ry(c,2.75f);V q=c;f t=ss(.9f,1.4f,c.y);V e=sub(q,v(0,1.25f,0));e=rx(e,.35f*t);q=add(e,v(0,1.25f,0));f h=body(mul(q,1/1.45f),3,0,0,&m)*1.45f*.9f;U(h,m);}
 {V c=sub(p,v(1.15f,.05f,.15f));c=ry(c,.4f);U(ell(sub(c,v(0,.26f,0)),v(.17f,.24f,.22f)),HAIR);U(ell(sub(c,v(0,.55f,.12f)),v(.16f,.15f,.19f)),HAIR);U(ell(sub(c,v(0,.50f,.30f)),v(.07f,.06f,.10f)),APRON);for(int s=-1;s<=1;s+=2)U(ell(sub(c,v(s*.13f,.62f,.06f)),v(.05f,.13f,.07f)),HOLE);U(cap(c,v(0,.1f,-.2f),v(.12f*sinf(T*2),.38f,-.45f),.05f,.03f),HAIR);}
 for(int i=0;i<3;i++){static const f X[]={-2.6f,-1.5f,2.9f};V c=sub(p,v(X[i],-.75f,-5.5f-.8f*i));f h=hut(ry(c,.2f*(i-1)),.72f,.95f,.6f,&m);U(h,m);}*o=id;return d;}
static f m_maki(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-.95f,.22f,2.1f));c=rz(c,-.20f);c=rx(c,.42f);f h=sbar(mul(c,1/.72f),1,&m)*.72f;U(h,m);V q=sub(p,v(-.92f,1.52f,2.12f));q=rz(q,.06f*sinf(T));f k=flow(mul(q,1/.92f),1.1f,RED,&m)*.92f;U(k,m);}
 for(int i=0;i<26;i++){f z=2.6f-.42f*i*.9f,x=(h2(i,5)*2-1)*(1.6f+.35f*(3-z)*.5f);if(i<7&&x<.0f)x=.5f-x*.6f;V c=sub(p,v(x,.12f,z));if(fabsf(c.x)>.5f){U(fabsf(c.x)-.35f,id);continue;}f hh=.52f+.22f*h2(i,8),sw=.05f*sinf(T+i);U(cap(c,v(0,0,0),v(sw,hh,0),.022f,.018f),STEM);V q=sub(c,v(sw,hh+.05f,.02f));f a=atan2f(q.y,q.x);U(fmaxf(hypotf(q.x,q.y)-.17f-.03f*cosf(4*a+i),fabsf(q.z)-.05f)*.8f,RED);U(len(sub(q,v(0,0,.05f)))-.05f,HOLE);}
 {V c=sub(p,v(1.4f,0,-11));for(int i=0;i<4;i++){static const f X[]={-1.5f,-.5f,.6f,1.6f},H[]={1.5f,2.4f,1.9f,1.3f};V e=sub(c,v(X[i],0,0));U(box(sub(e,v(0,H[i]*.5f,0)),v(.36f,H[i]*.5f,.36f),0),STONE);V q=sub(e,v(0,H[i],0));U(fmaxf((hypotf(q.x,q.z)*1.8f+q.y-1.0f)*.45f,-q.y),ROOF);}U(box(sub(c,v(0,.5f,.2f)),v(2.3f,.5f,.2f),0),STONE);}*o=id;return d;}
static f m_zabor(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);for(int i=-3;i<=3;i++){f x=i*1.05f;f hh=i==0?1.35f:1.15f+.12f*h2(i+5,2);U(cap(p,v(x,0,1.0f),v(x+.04f*(i&1),hh,1.0f),.11f,.10f),WOOD);}for(int j=0;j<2;j++)U(box(rz(sub(p,v(0,.45f+.45f*j,1.10f)),.02f*(j?1:-1)),v(4,.075f,.04f),.01f),WOOD);
 {V q=mul(sub(p,v(.02f,1.78f,1.02f)),1/.50f);q=ry(q,-.45f);q=rz(q,.06f);f h=helm(q,&m)*.50f;U(h,m);}
 {f n=.10f*fmaxf(0,sinf(T*2));V c=sub(p,v(.02f,2.36f,1.02f));c=ry(c,.9f);U(ell(sub(c,v(0,.12f,-.02f)),v(.13f,.14f,.22f)),CLOTH);U(len(sub(c,v(0,.28f-n*.4f,.14f+n*.3f)))-.11f,CLOTH);U(cap(c,v(0,.27f-n*.5f,.22f+n*.3f),v(0,.25f-n*.8f,.34f+n*.3f),.035f,.008f),BEARD);U(cap(c,v(0,.12f,-.18f),v(0,.22f,-.46f),.06f,.03f),CLOTH);U(ell(sub(c,v(0,.06f,.06f)),v(.10f,.11f,.15f)),APRON);}
 for(int i=0;i<3;i++){static const f X[]={-2.35f,1.95f,4.0f},Z[]={-3.4f,-4.2f,-6.5f};V c=sub(p,v(X[i],0,Z[i]));f h=hut(c,.95f,1.25f,.8f,&m);U(h,m);}{V c=sub(p,v(3.05f,0,-2.6f));f h=tree(c,&m);U(h,m);}*o=id;return d;}
static f m_doroga(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-.75f,.04f,1.2f));f h=who(c,0,1.75f,3.14159f-.15f,.04f*fabsf(sinf(T)),&m);U(h,m);}{V c=sub(p,v(.72f,.04f,1.0f));f h=who(c,10,1.65f,3.3f,.03f*fabsf(sinf(T+2)),&m);U(h,m);}
 for(int i=0;i<4;i++){static const f X[]={-3.0f,-1.1f,1.5f,3.4f},Z[]={-7.f,-9.5f,-8.2f,-7.4f};V c=sub(p,v(X[i],.1f,Z[i]));f h=hut(ry(c,.15f*(1-i)),1.0f,1.25f,.8f,&m);U(h,m);}*o=id;return d;}
static f m_vedra(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(.3f,0,-1.1f));U(box(sub(c,v(0,1.5f,-.8f)),v(2.6f,1.5f,.8f),.02f),WALL);U(roof(v(c.z+.8f,c.y,c.x),1.05f,2.9f,2.9f,1.3f)*.7f,ROOF);U(box(sub(c,v(-1.0f,.95f,.03f)),v(.50f,.95f,.06f),.02f),DOOR);U(fmaxf(box(sub(c,v(-1.0f,1.0f,.03f)),v(.62f,1.06f,.10f),.02f),-box(sub(c,v(-1.0f,.93f,.03f)),v(.50f,.97f,.5f),0)),WOOD);{V q=sub(c,v(1.05f,1.55f,.03f));U(box(q,v(.42f,.42f,.04f),0),LIT);U(fmaxf(box(q,v(.52f,.52f,.08f),.01f),-fmaxf(fabsf(fabsf(q.x)-.21f)-.17f,fabsf(fabsf(q.y)-.21f)-.17f)),WOOD);}}
 for(int i=0;i<4;i++){V c=sub(p,v(-.1f+.72f*i,.04f,-.35f));f h=buck(c,&m);U(h,m);for(int j=0;j<3;j++){f a=j*2.1f+i,sw=.03f*sinf(T+i+j);U(cap(c,v(0,.4f,0),v(.16f*cosf(a)+sw,.85f+.12f*h2(i,j),.12f*sinf(a)),.03f,.02f),LEAF);U(ell(rz(sub(c,v(.20f*cosf(a)+sw,.80f,.12f*sinf(a))),a),v(.13f,.05f,.05f))*.7f,LEAF);}U(len(sub(c,v(.02f*sinf(T+i),1.0f+.08f*(i&1),.02f)))-.115f,PLATE);}
 if(!NOS){f a=.30f+.22f*sinf(T);V c=sub(p,v(-1.35f,.03f,.75f));c=ry(c,1.05f);V e=sub(c,v(0,.75f,0));e=rx(e,-a*ss(-.2f,.5f,e.y));c=add(e,v(0,.75f,0));f h=body(mul(c,1/1.6f),1,0,0,&m)*1.6f*.8f;U(h,m);}*o=id;return d;}
static f m_semya(V p,int*o){f d=1e9;int id=0,m;f g=p.y+.35f*(hypotf(p.x,p.z)*.35f)-.10f*fbm(p.x*2.4f,p.z*2.4f)-.32f*exp(-dot(p,p)*.6f);U(g*.6f,CRUST);f gr=PP;f h=.55f+.0f*gr;U(cap(p,v(0,.25f,0),v(.05f*sinf(T),.25f+h,0),.045f,.035f),LEAF);for(int s=-1;s<=1;s+=2){V q=rz(sub(p,v(s*.24f+.03f*sinf(T),.62f,.02f)),-s*.55f);U(ell(q,v(.26f,.075f,.10f))*.6f,LEAF);}
 {V q=sub(p,v(.05f*sinf(T),.92f,0));f k=ell(q,v(.15f,.20f,.15f))-.012f*cosf(atan2f(q.x,q.z)*4);U(k*.8f,RED);}
 {V c=sub(p,v(1.55f,-.10f,-.5f));f k=buck(mul(rz(c,.12f),1/1.25f),&m)*1.25f;U(k,m);}*o=id;return d;}
static f map0(V p){switch(S){case 60:return m_nebo(p,&ID);case 61:return m_maki(p,&ID);case 62:return m_zabor(p,&ID);case 63:return m_doroga(p,&ID);case 64:return m_semya(p,&ID);case 66:return m_vedra(p,&ID);case 40:return m_lager(p,&ID);case 41:return m_flagi(p,&ID);case 42:return m_snegov(p,&ID);case 43:return m_uhod(p,&ID);case 44:return m_cvet(p,&ID);case 45:return m_troe(p,&ID);case 46:return m_mirk(p,&ID);case 47:return m_dar(p,&ID);case 48:return m_stup(p,&ID);case 49:return m_rost(p,&ID);case 50:return m_shagi(p,&ID);case 30:return m_gorod(p,&ID);case 31:return m_stol(p,&ID);case 32:return m_lico(p,&ID);case 33:return m_klyat(p,&ID);case 34:return m_sneg(p,&ID);case 35:return m_pole(p,&ID);case 36:return m_tron(p,&ID);case 37:return m_cher(p,&ID);case 20:return m_les(p,&ID);case 21:return m_koster(p,&ID);case 22:return m_plechi(p,&ID);case 23:return m_lep(p,&ID);case 24:return m_led(p,&ID);case 25:return m_kray(p,&ID);case 26:return m_krug(p,&ID);case 27:return m_brb(p,&ID);case 10:return m_abbey(p,&ID);case 11:return m_bell(p,&ID);case 12:return m_vats(p,&ID);case 13:return m_girl(p,&ID);case 14:return m_lesson(p,&ID);case 15:return m_dno(p,&ID);case 16:return m_izba(p,&ID);default:return m_hands(p,&ID);}}
static f map(V p){WD=1e9f;return map0(p);}
static V grad(V p){f e=.0035f;f a=map(add(p,v(e,-e,-e))),b=map(add(p,v(-e,-e,e))),c=map(add(p,v(-e,e,-e))),d=map(add(p,v(e,e,e)));return nrm(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static f shadow(V p,V l,f mx,f k){f t=.03f,r=1;for(int i=0;i<90&&t<mx;i++){f d=map(add(p,mul(l,t)));if(d<.0008f)return 0;r=fminf(r,k*d/t);t+=cl(d,.012f,.3f);}return r;}
static f ao(V p,V n){f o=0;for(int i=1;i<=4;i++){f h=.06f*i;o+=(h-map(add(p,mul(n,h))))/(i+.5f);}return cl(1-o*3.2f,0,1);}
static f env(V r){f a=ss(.15f,.35f,-r.x*.75f+r.y*.35f+r.z*.35f);f b=ss(.90f,.96f,r.x*.86f+r.y*.1f-r.z*.45f);return fmaxf(a,b*.9f);}
static f poppyf(f x,f y){f u=x,w=y;f r=hypotf(u,w*1.05f),a=atan2f(w,u),R=.30f+.05f*cosf(4*a+.5f);if(r<.08f)return 1;if(fabsf(r-R)<.022f)return 1;if(r<R&&r>.13f&&fabsf(sinf(2*a+.25f))<.07f)return 1;if(w<-R*.9f&&w>-.95f&&fabsf(u-.07f*sinf(w*6))<.022f)return 1;for(int s=-1;s<=1;s+=2){f q=(u-s*.17f)*.8f+(w+.62f)*s*.6f,z=-(u-s*.17f)*s*.6f+(w+.62f)*.8f;f e=hypotf(q/.17f,z/.06f);if(fabsf(e-1)<.20f)return 1;}return 0;}
typedef struct{V a,b;f fv;V L,L2;f mx,k,far;int pt;V lp;int n;}C;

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

enum{C0,CSKY,CWAT,CGRS,CLEF,CROF,CSKN,CHAR_,CWOD,CSTN,CGLD,CSTL,CYEL,CBLU,CGRN,CORG,CVIO,CDRK,CLIT,CSNW,CBRD,CRED,CHSE,CDRM,CNGT,CTEA,CPNK};

static int cls(int id,int w,int X,int Y){int spring=S==60||S==61||S==62||S==66;
 int cl=w==0||w==20||w==3||w==10?CBLU:w==1?CGRN:w==2||w==19?CYEL:w==5||w==15?CVIO:w==12?CTEA:w==18?CDRK:CORG;
 switch(id){case SKY:return S==48||S==64||S==31?C0:CSKY;case SNOW:return S==66&&Y<78?C0:spring?CGRS:S==31?C0:CSNW;case GROUND:return CWOD;case CRUST:return S==31?CYEL:CWOD;case STONE:return CSTN;case WALL:case HOUSE:return CHSE;case ROOF:return CROF;case WOOD:return CWOD;case DOOR:return CTEA;case LEAF:case STEM:return CLEF;
 case SKIN:return S==61||S==49||S==44?CDRM:CSKN;case APRON:return S==61||S==49||S==44?CDRM:S==43?CSNW:C0;case HAIR:return S==60&&w!=3?CWOD:CHAR_;case BEARD:return w==9?CWOD:CBRD;case METAL:return w==10?CGLD:CSTL;case MAIL:return CSTL;case PLATE:return (X/9)&1?CYEL:CVIO;case LIT:return CLIT;case SIL:return S==31?CNGT:C0;
 case CLOTH:case DARK:return S==62?CBLU:S==61||S==49&&X<58&&Y>88?CWOD:cl;case PAT:case STRIPE:return w==10?CPNK:w==19?CORG:cl;}return C0;}
int main(int c,char**A){NOS=getenv("NOS")!=0;S=atoi(A[1]);int F0=c>2?atoi(A[2]):-1,st=c>3?atoi(A[3]):0,sp=c>4?atoi(A[4]):1;
 C z;memset(&z,0,sizeof z);z.mx=6;z.k=14;z.far=22;z.n=24;
 #define CM(ax,ay,az,bx,by,bz,f0) z.a=v(ax,ay,az);z.b=v(bx,by,bz);z.fv=f0;
 #define LL(a1,b1,c1,a2,b2,c2) z.L=nrm(v(a1,b1,c1));z.L2=nrm(v(a2,b2,c2));
 switch(S){
 case 60:CM(.0f,.55f,7.6f,.1f,2.35f,0,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=22;break;
 case 61:CM(.15f,1.75f,7.4f,.15f,1.45f,-1,.34f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=26;break;
 case 62:CM(.2f,1.55f,6.9f,.15f,1.75f,-1,.30f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=20;break;
 case 63:CM(.0f,2.0f,8.0f,.0f,1.45f,-2,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=26;break;
 case 64:CM(.0f,1.0f,6.0f,.10f,.85f,0,.24f)LL(-.55f,.62f,.55f,1,.4f,-.4f)z.mx=3;z.k=20;break;
 case 66:CM(-.05f,1.75f,7.6f,-.02f,1.35f,0,.30f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=18;break;
 case 40:CM(.15f,1.75f,8.4f,.10f,1.90f,-2,.37f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=26;break;
 case 41:CM(.0f,1.35f,8.0f,.0f,1.65f,-2,.37f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=24;break;
 case 42:CM(.05f,1.55f,7.2f,.05f,1.20f,0,.29f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=16;break;
 case 43:CM(.25f,1.85f,7.6f,.15f,1.20f,-1,.31f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=20;break;
 case 44:CM(.10f,1.75f,6.6f,.0f,1.22f,0,.275f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=14;break;
 case 45:CM(.0f,1.75f,7.8f,.0f,1.28f,0,.325f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=16;break;
 case 46:CM(.0f,1.55f,7.2f,.0f,1.22f,0,.285f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=16;break;
 case 47:CM(.0f,1.75f,7.8f,.05f,1.62f,0,.295f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=16;break;
 case 48:CM(.0f,3.9f,5.2f,.05f,.28f,0,.315f)LL(-.50f,.80f,.40f,1,.35f,-.4f)z.mx=4;z.k=22;break;
 case 49:CM(.25f,1.65f,7.6f,.30f,1.35f,-1,.32f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=20;break;
 case 50:CM(.0f,1.45f,7.8f,.10f,1.45f,-1,.32f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=20;break;
 case 30:CM(-.35f,1.75f,7.9f,.10f,1.95f,-3,.40f)LL(-.62f,.62f,.55f,1,.4f,-.3f)z.mx=9;z.k=60;z.far=30;break;
 case 31:CM(.0f,2.15f,7.4f,.0f,1.45f,0,.325f)z.pt=1;z.lp=v(.0f,3.05f,1.9f);z.L2=nrm(v(1,.5f,-.4f));z.mx=4;z.k=16;break;
 case 32:CM(.0f,1.75f,7.6f,.0f,1.45f,0,.285f)LL(-.42f,.55f,.80f,1,.4f,-.4f)z.mx=4;z.k=22;break;
 case 33:CM(.0f,1.75f,8.0f,.05f,1.65f,0,.315f)LL(-.55f,.62f,.55f,1,.4f,-.4f)z.mx=5;z.k=24;break;
 case 34:CM(.2f,1.45f,8.2f,.3f,1.45f,-2,.35f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=26;break;
 case 35:CM(-.1f,2.2f,5.6f,-.1f,.40f,.2f,.33f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=16;break;
 case 36:CM(.0f,2.0f,7.2f,.0f,2.05f,-1,.34f)LL(-.45f,.60f,.62f,1,.4f,-.4f)z.mx=6;z.k=26;break;
 case 37:CM(.0f,.2f,7.0f,.02f,-.12f,0,.235f)LL(-.62f,.50f,.60f,1,.35f,-.4f)z.mx=3;z.k=20;break;
 case 20:CM(.35f,1.55f,8.4f,.0f,1.75f,-2,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=15.5f;break;
 case 21:CM(.0f,3.0f,7.8f,.0f,1.05f,0,.315f)z.pt=1;z.lp=v(.0f,1.55f,1.45f);z.L2=nrm(v(.2f,.6f,-.6f));z.mx=4;z.k=14;break;
 case 22:CM(-.55f,1.15f,6.9f,.0f,1.62f,1,.345f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=13;break;
 case 23:CM(.0f,1.75f,6.4f,.0f,.95f,-1,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=15;break;
 case 24:CM(.0f,7.6f,.9f,.12f,0,.0f,.285f)LL(-.45f,.85f,.30f,1,.6f,-.4f)z.mx=3;break;
 case 25:CM(.35f,1.75f,7.6f,.35f,1.55f,-3,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=40;break;
 case 26:CM(.0f,6.4f,7.6f,.0f,.55f,.0f,.34f)LL(-.55f,.75f,.45f,1,.4f,-.4f)z.mx=3;break;
 case 27:CM(.10f,1.25f,7.2f,.08f,1.55f,0,.31f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=14.5f;break;
 case 10:CM(-.3f,1.5f,8.6f,.10f,1.95f,-2,.36f)LL(-.45f,.50f,.80f,1,.4f,-.3f)z.mx=12;z.k=40;z.far=30;break;
 case 11:CM(-.6f,.35f,8.6f,.05f,.75f,0,.36f)LL(-.62f,.55f,.60f,1,.4f,-.4f)z.mx=6;z.k=30;break;
 case 12:CM(.10f,1.75f,5.4f,.0f,1.25f,-4,.50f)LL(-.5f,.7f,.5f,1,.3f,-.5f)z.pt=1;z.lp=v(-.6f,3.6f,3.2f);z.mx=9;z.k=20;break;
 case 13:CM(.0f,2.0f,7.4f,.08f,1.70f,0,.325f)LL(-.35f,.6f,.75f,1,.3f,-.4f)z.mx=6;z.k=26;break;
 case 14:CM(.0f,1.75f,7.6f,.0f,1.55f,0,.315f)LL(-.3f,.6f,.7f,1,.4f,-.4f)z.pt=1;z.lp=v(0,2.3f,2.6f);z.mx=4;z.k=16;break;
 case 15:CM(.0f,8.8f,.9f,.0f,0,.0f,.315f)LL(-.45f,.85f,.30f,1,.6f,-.4f)z.mx=4;z.k=20;break;
 case 16:CM(.0f,1.95f,6.9f,.0f,1.05f,0,.345f)z.pt=1;z.lp=v(.05f,1.35f,1.0f);z.L2=nrm(v(1,.5f,-.4f));z.mx=4;z.k=16;break;
 case 17:CM(.0f,6.6f,6.6f,.0f,.45f,.05f,.33f)LL(-.55f,.75f,.45f,1,.4f,-.4f)z.mx=4;z.k=24;break;
 case 0:CM(-1.5f,.85f,7.4f,.25f,2.75f,-2,.44f)LL(-.72f,.55f,.45f,1,.4f,-.3f)z.mx=12;z.k=40;z.far=30;break;
 case 1:CM(-.6f,2.35f,5.9f,-.12f,1.28f,-.6f,.46f)LL(-.4f,.8f,.4f,1,.4f,-.5f)z.pt=1;z.lp=v(-2.6f,4.6f,2.2f);z.mx=6;z.k=30;break;
 case 2:CM(0,.62f,5.2f,.0f,.42f,0,.215f)LL(-.55f,.42f,.75f,1,.35f,-.4f)z.mx=3;z.k=22;break;
 case 3:CM(.45f,2.5f,4.4f,.12f,-.20f,.1f,.285f)LL(-.65f,.62f,.42f,1,.3f,-.5f)z.mx=4;z.k=26;z.n=12;break;
 case 4:CM(.0f,1.55f,7.0f,.02f,1.45f,0,.285f)LL(-.35f,.34f,.85f,1,.3f,-.5f)z.mx=6;z.k=30;break;
 case 5:CM(-.5f,1.45f,8.2f,-.05f,1.85f,-1,.295f)LL(.55f,.62f,.40f,-1,.5f,-.2f)z.mx=6;z.k=30;break;
 case 6:CM(.7f,.75f,6.4f,.0f,-.02f,.4f,.285f)LL(-.45f,.62f,.62f,1,.3f,-.5f)z.mx=4;z.k=20;z.n=12;break;
 default:CM(.05f,.15f,6.2f,.15f,.12f,-1,.30f)z.pt=1;z.lp=v(-.4f,.9f,8.5f);z.L2=nrm(v(1,.3f,.2f));z.mx=12;z.k=60;z.n=48;}
 if(F0==-2){printf("%d\n",z.n);return 0;}
 static const f B[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};
 for(int F=0;F<z.n;F++){if(F0>=0&&F!=F0)continue;if(F0==-1&&F%sp!=st)continue;PP=(f)F/(z.n-1);f PF=PP;T=6.28318f*F/z.n;
 V ro=z.a,ta=z.b;V w=nrm(sub(ta,ro)),u=nrm(crs(w,v(0,1,0))),q=crs(u,w);static f val[N][N],dep[N][N];static int idm[N][N],gkm[N][N];
 for(int Y=0;Y<N;Y++)for(int X=0;X<N;X++){f sum=0,dm=0;int cnt[60]={0};
  for(int k=0;k<9;k++){f sX=((X+(k%3+.5f)/3)/N*2-1)*z.fv,sY=-((Y+(k/3+.5f)/3)/N*2-1)*z.fv;V rd=nrm(add(w,add(mul(u,sX),mul(q,sY))));f xx=sX/z.fv,yy=sY/z.fv;f t=S==7?4.2f:S==12?.2f:.5f;int id=SKY;
   for(int i=0;i<230;i++){PP=PF;f d=map(add(ro,mul(rd,t)));if(d<.0014f*(1+t*.25f)){id=ID;break;}t+=d*.88f;if(t>z.far)break;}
   f gu=GU,gv=GV;int gk=GK;f vl=0;if(k==4||!k)gkm[Y][X]=WH;
   if(id==SKY){if(S==30)vl=1.2f;else if((S==34||S==35||S>=40&&S!=48&&S!=64))vl=1.2f;else if(S==37){f q=hypotf(xx-.02f,yy-.36f);vl=q<.50f+.012f*sinf(atan2f(xx,yy-.36f)*9+T)?1.2f:0;}else if(S==20||S==22||S==23||S==27)vl=1.2f;else if(S==25)vl=1.2f;else if(S==21){vl=.0f;if(h2(X*3,Y*5)>.992f&&yy>.35f)vl=1.2f;}else if(S==0)vl=mix(1.2f,.35f,ss(.35f,1.05f,yy+.6f*(fbm(xx*1.5f+3,yy*5)-.5f)));else if(S==10){vl=.03f;f r=hypotf(xx+.52f,yy-.66f);vl=r<.15f?1.2f:.03f+.25f*ss(.6f,.15f,r);if(h2(X*3,Y*5)>.994f&&yy>.0f)vl=1.2f;}else if(S==11)vl=mix(.0f,.55f,ss(.9f,-.6f,yy));else if(S==5){f r=hypotf(xx+.62f,yy-.68f);vl=r<.12f?1.2f:.22f*ss(.5f,.1f,r);if(h2(X*3,Y*5)>.994f&&yy>.1f)vl=1.2f;}}
   else{V p=add(ro,mul(rd,t));PP=PF;V n=grad(p),r=sub(rd,mul(n,2*dot(rd,n)));V ll=z.pt?nrm(sub(z.lp,p)):z.L;f df=fmaxf(dot(n,ll),0);PP=PF;f sh=df>0?shadow(add(p,mul(n,.015f)),ll,z.mx,z.k):0,a=ao(p,n),rim=powf(1-fmaxf(-dot(n,rd),0),2.2f)*fmaxf(dot(n,z.L2),0),lit=df*sh;
    if(S==16||S==14||S==12){f r2=len(sub(z.lp,p));lit*=S==12?cl(30/(r2*r2),.35f,1.6f):cl((S==16?4.2f:7.5f)/(r2*r2),0,1.7f);}if(S==1){f r2=len(sub(z.lp,p));lit*=cl(26/(r2*r2),0,1.4f);}
    if(S>=20&&S!=21&&S!=24&&(S<30||(S==34||S==35||S>=40&&S!=48&&S!=64))){sh=1;lit=.30f+.75f*df;}if(S==21){f r2=len(sub(z.lp,p));lit*=cl(7.5f/(r2*r2),0,1.7f);}
    switch(id){
    case BIRCHM:{V q=p;f mk=bmark(v(p.x*3-floorf(p.x*3*.33f)*0,p.y,p.z));{f y=p.y*3.6f;int j=(int)floorf(y);f fy=y-j,u=n.x*1.5f+h2(j,(int)floorf(p.x*.8f+20))*3;int i=(int)floorf(u);mk=!(h2(i+20,j+(int)floorf(p.x*.8f+20)*5)>.50f&&fy>.28f&&fy<.60f);}vl=S==21?(df>.45f?.9f:.0f)*mk*(p.y<2.9f?1:0):(n.x>.62f?.0f:1.15f)*mk;(void)q;break;}
    case METAL:vl=env(r)*.65f+.35f*lit+rim*2.2f+powf(fmaxf(dot(r,ll),0),18)*sh;if((S>=20&&S<30||S==34||S>=40&&S!=48&&S!=64)&&S!=21&&S!=24)vl=df>.42f?1.0f:.05f;if(S==5)vl=lit*.35f+rim*1.6f;break;
    case MAIL:case CLOTH:vl=lit*.45f*a+rim*1.6f;if(S>=20&&S<30||S==34||S>=40&&S!=48&&S!=64)vl=.03f;break;case DARK:vl=lit*.28f+rim*1.4f;break;case HOLE:case SIL:vl=0;break;
    case SKIN:vl=(lit*1.2f+.14f)*mix(.35f,1,a)+rim;break;case BEARD:vl=(lit*1.35f+.16f)*mix(.3f,1,a)+rim;break;case HAIR:vl=lit*.35f*a+rim;break;
    case SNOW:vl=(lit*1.6f+.10f)*mix(.5f,1,a);if((S>=20&&S<30||(S==34||S==35||S>=40&&S!=48&&S!=64))&&S!=21){vl=1.1f;break;}if(S==21){f q=hypotf(p.x*.72f,p.z-1.25f)+.12f*sinf(atan2f(p.x,p.z)*9+T)+.08f*sinf(T*2);vl=q<1.75f?1.1f:(p.y>.35f?1.0f:0);break;}if(S==0){vl=mix(.14f,1.2f,sh)*(.6f+.9f*df);vl=mix(vl,1.1f,ss(9,20,t));}break;
    case APRON:vl=(.25f+lit*1.2f)*mix(.4f,1,a);break;case FLOUR:vl=(.38f+lit*1.1f)*mix(.5f,1,a);if(S==2)vl=(.10f+lit*1.5f)*mix(.4f,1,a);break;
    case STEM:vl=.05f;break;case STONE:if(S==33||S==36||S==32||S==12||S==14||S==10){f y=p.y*(S==10?2.6f:2.2f),u=(S==10?p.x*1.6f+p.z:S==14&&fabsf(n.z)>.7f?p.x*1.2f:p.z*1.2f)+.5f*((int)floorf(y+20)&1);int by=(int)floorf(y+20),bu=(int)floorf(u+50);y-=floorf(y);u-=floorf(u);vl=((y<.09f||u<.05f)?.03f:(.05f+lit*1.1f)*(.6f+.5f*h2(bu,by)))*mix(.4f,1,a);break;}vl=(lit*1.25f+.05f)*mix(.35f,1,a)*(.75f+.5f*fbm(p.x*5+p.z*3,p.y*6));break;
    case GROUND:if(S==32||S==33||S==36){int q=((int)floorf(p.x*.9f+50)+(int)floorf(p.z*.9f+50))&1;vl=q?(.10f+lit*1.1f)*mix(.5f,1,a):.02f;}else if(S==31||S==17||S==13||S==14||S==16){f x=p.x*1.6f+.5f*((int)floorf(p.z*1.6f+50)&1),y=p.z*1.6f;x-=floorf(x);y-=floorf(y);vl=(x<.05f||y<.07f)?0:(.04f+lit*(S==17?.20f:.75f))*mix(.5f,1,a);}else if(S==5)vl=lit*.30f*(fbm(p.x*5,p.z*5)>.45f)+.02f;else{f x=p.x*2.2f;x-=floorf(x);vl=(x<.07f?0:(.05f+lit*1.0f))*(h2((int)(p.x*40+400),(int)(p.z*40+400))>.8f?1.6f:1);}break;
    case WALL:{if(S==13||S==16)lit*=.42f;f y=S==0?p.y*3.6f:S==7||S>=10?p.x*1.5f:atan2f(p.x,p.z+.6f)*7;if(S==1&&p.y>2&&t<5.6f&&hypotf(p.x,p.z+.6f)<3)y=p.x*7;f k2=floorf(y);y-=k2;vl=(.06f+lit*(S==7?.60f:.95f))*mix(.5f,1,a);if(S==1)vl*=.75f;if(y<(S==7?.045f:.09f))vl*=.1f;if(S==7&&fabsf(sinf(p.y*5+h2((int)k2,3)*30+sinf(y*4)*1.2f))<.05f)vl*=.35f;break;}
    case ROOF:{f y=p.y*4.4f;f fy=y-floorf(y);vl=(.05f+lit*.75f)*(fy<.2f?.2f:1);break;}
    case WOOD:{f y=(S==3?p.z*2.2f+.05f*sinf(p.x*3):p.y*8);y-=floorf(y);vl=(S==5?lit*.35f+rim*.7f:lit*.95f*a+rim*1.2f+.04f)*(y<.14f?.35f:1);break;}
    case DOOR:{f x=p.x*5;x-=floorf(x);vl=x<.14f?0:lit*.5f+.08f;break;}case GLASS:vl=.05f;break;
    case HOUSE:if(S==4){f y=p.y*2.6f,x=p.x*1.3f+.5f*((int)floorf(y)&1);y-=floorf(y);x-=floorf(x);vl=(y<.10f||x<.05f)?.05f:(.05f+lit*.85f)*(.55f+.6f*h2((int)floorf(p.x*1.3f+.5f*((int)floorf(p.y*2.6f)&1)),(int)floorf(p.y*2.6f)));}else vl=lit*.45f+rim*.5f;break;
    case PLATE:{vl=(.35f+lit*.95f)*mix(.6f,1,a);if(poppyf(gu/1.05f,(gv-.35f)/1.05f)>.5f)vl=0;break;}
    case PAT:vl=pat(gk,gu,gv)>.5f?(.15f+lit*1.2f)*mix(.4f,1,a):0;break;case LIT:vl=1.25f;break;
    case CRUST:vl=(lit*.75f+.03f)*mix(.3f,1,a)*(.7f+.6f*fbm(p.x*7,p.z*7+p.y*4))+rim*.8f;break;
    case LETTER:{f x=(gu+.9f)*3.6f,y=(gv+.9f)*3.4f;int cx=(int)floorf(x),cy=(int)floorf(y);f fx=x-cx,fy=y-cy;int gx=(int)floorf(fx*4),gy=(int)floorf((1-fy)*6);vl=1.0f;if(GL((int)(h2(cx,cy)*8),gx,gy)&&h2(cx+7,cy)>.12f)vl=0;break;}
    case LEAF:vl=.2f+lit*1.2f;break;case RED:vl=1.2f;break;default:vl=.3f*lit;}
    if((S==15||S==24)&&id==FLOUR)vl=1.1f;if(S==24&&id==METAL)vl=.45f;if((S==25||S==30||S>=34)&&id==FIG)vl=.0f;if(S>=40&&S!=48&&S!=64){if(id==WALL)vl=n.z>.4f?1.05f:.3f;if(id==ROOF){f y=p.y*5;y-=floorf(y);vl=y<.22f?.0f:df>.18f?1.0f:.45f;}if(id==STONE)vl=df>.25f?1.0f:.3f;if(id==LEAF){vl=df>.38f?1.0f:.05f;}if(id==DOOR){f x=p.x*5;x-=floorf(x);vl=x<.2f?0:.95f;}if(id==WOOD&&S>=60)vl=0;if(S>=60&&id==PLATE)vl=1.1f;if(id==STRIPE){f y=p.y*6;y-=floorf(y);vl=y<.5f?1:.0f;}if(id==APRON)vl=df>.12f||n.y>.3f?1.1f:.45f;if(id==STEM)vl=0;if(id==SKIN)vl=df>.10f?1.05f:.35f;if(id==HAIR)vl=.03f;if(id==PAT)vl=pat(gk,gu,gv)>.5f?1.0f:.0f;if(id==WOOD)vl=S>=60?(df>.30f?1.0f:.1f):df>.5f?.45f:.05f;if(id==BEARD)vl=df>.2f?1.0f:.35f;}if(S==35&&id==SKIN)vl=1.0f;if(S==30&&id==SNOW)vl=1.0f;if(S==30&&id==GROUND){f x=p.x*1.1f+.5f*((int)floorf(p.z*1.1f+50)&1),y=p.z*1.1f;x-=floorf(x);y-=floorf(y);vl=(x<.05f||y<.07f)?.1f:sh<.3f?.0f:1.0f;}if((S==32||S==33||S==36)&&id==WALL){f x=p.x*1.5f;x-=floorf(x);vl=x<.045f?.5f:.03f;}if(S==30&&id==WALL)vl=n.z*0+lit>.30f?1.0f:.05f;if(S==36&&id==STEM)vl=.0f;if(S==31){f r2=len(sub(z.lp,p));vl*=cl(9/(r2*r2),.3f,1.5f);}if(S==15&&id==WOOD)vl*=1.5f;if(S==5&&id!=LIT&&id!=SIL&&id!=GROUND){V wl=sub(v(.35f,1.75f,.2f),p);f r2=dot(wl,wl);if(p.z>-.3f)vl+=.9f*fmaxf(dot(n,nrm(wl)),0)/(.4f+r2*.6f)*(id==METAL?1:.5f);}
    if(S==5&&id==GROUND&&p.z>-.4f){f q2=fmaxf(fabsf(p.x-.35f)-.75f-.25f*(p.z+.4f),fabsf(p.z-1.3f)-.9f);vl+=.55f*ss(.25f,-.1f,q2);}
    dm+=t;}
   if(id==SKY)dm+=34;cnt[id]++;sum+=cl(vl,0,1.25f);}
  int b=0;for(int i=1;i<60;i++)if(cnt[i]>cnt[b])b=i;val[Y][X]=sum/9;idm[Y][X]=b;dep[Y][X]=dm/9;}
 static unsigned char out[N][N];
 calm(N,N,N,&val[0][0],&idm[0][0],0,&out[0][0],0,.13f,.80f);static unsigned char o0[N][N];memcpy(o0,CO,sizeof o0);
 for(int y=0;y<N-1;y++)for(int x=0;x<N-1;x++)for(int k=0;k<2;k++){int X=x+!k,Y=y+k,i1=idm[y][x],i2=idm[Y][X];f a=dep[y][x],b=dep[Y][X],th=i1==i2?.42f+.03f*fminf(a,b):.12f+.02f*fminf(a,b);if(!((S>=20&&S<30||(S==34||S==35||S>=40&&S!=48&&S!=64))&&(i1==SNOW&&i2==SKY||i1==SKY&&i2==SNOW)&&S!=25)&&fabsf(a-b)>th&&!(i1==i2&&(i1==SNOW||i1==GROUND))){f m=(val[y][x]+val[Y][X])*.5f;int near=a<b;if(o0[y][x]==1&&o0[Y][X]==1){if(near)out[y][x]=0;else out[Y][X]=0;}else if(m<(HM==0?.30f:.14f)&&(HM==2||!o0[y][x]&&!o0[Y][X])&&!(i1==HOLE||i2==HOLE||i1==SIL||i2==SIL)){if(near)out[y][x]=1;else out[Y][X]=1;}}}
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){if(idm[y][x]==RED)out[y][x]=2;}
 if(S==2)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++)if(idm[y][x]!=RED&&(idm[y][x-1]==RED||idm[y][x+1]==RED||idm[y-1][x]==RED||idm[y+1][x]==RED))out[y][x]=0;
 if(S==1||S==2||S==6)for(int i=0;i<60;i++){int x=h2(i,3)*N,y=((int)(h2(i,4)*N)+(int)(F*(float)N/z.n*(1+(i&1))))%N;x=(x+(int)(3*sinf(T+i)))&127;if(idm[y][x]!=RED&&out[y][x]==0)out[y][x]=1;}
 if(S==23)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++)if(idm[y][x]!=RED&&idm[y][x]==SKY){}
 if(S==20||S==22||S==23||S==25||S==26||S==27||(S==34||S==35||S>=40&&S!=48&&S<60||S==63))for(int i=0;i<(S==41||S==43||S==50?60:S==34?46:16);i++){int x=(int)(h2(i,3)*N+4*sinf(T+i)+N)%N,y=((int)(h2(i,4)*N)+(int)(F*(float)N/z.n))%N;if(idm[y][x]==SKY)out[y][x]=out[y][x]?0:1;}
 char fn[64];sprintf(fn,NOS?"f/n%d_%03d.raw":"f/m%d_%03d.raw",S,F);for(int y=0;y<N;y++)for(int x=0;x<N;x++)out[y][x]|=cls(idm[y][x],gkm[y][x],x,y)<<2;FILE*fp=fopen(fn,"wb");fwrite(out,1,N*N,fp);fclose(fp);}
}
