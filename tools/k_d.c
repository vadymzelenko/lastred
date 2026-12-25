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
static int S;static f T;static int ID;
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
 *o=id;return d;}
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
static f map(V p){switch(S){case 0:return city(p,&ID);case 1:return cloths(p,&ID);case 2:return queen(p,&ID);case 3:return flower(p,&ID);case 4:return steal(p,&ID);case 5:return faces(p,&ID);case 6:return street(p,&ID);case 7:return ruin(p,&ID);case 8:return wake(p,&ID);case 9:return walk(p,&ID);case 10:return sign(p,&ID);case 11:return well(p,&ID);case 12:return glove(p,&ID);case 13:return petalKnight(p,&ID);case 14:return hill(p,&ID);default:return owl(p,&ID);}}
static V grad(V p){f e=.0035f;f a=map(add(p,v(e,-e,-e))),b=map(add(p,v(-e,-e,e))),c=map(add(p,v(-e,e,-e))),d=map(add(p,v(e,e,e)));return nrm(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static f shadow(V p,V l,f mx,f k){f t=.03f,r=1;for(int i=0;i<70&&t<mx;i++){f d=map(add(p,mul(l,t)));if(d<.0008f)return 0;r=fminf(r,k*d/t);t+=cl(d,.012f,.3f);}return r;}
static f ao(V p,V n){f o=0;for(int i=1;i<=4;i++){f h=.06f*i;o+=(h-map(add(p,mul(n,h))))/(i+.5f);}return cl(1-o*3.2f,0,1);}
static f env(V r){ // студийное отражение для металла
 r=ry(r,.0f);f a=ss(.15f,.35f,-r.x*.75f+r.y*.35f+r.z*.35f);f b=ss(.90f,.96f,r.x*.86f+r.y*.1f-r.z*.45f);f c=ss(.02f,.0f,fabsf(r.y+.22f))*.0f;return fmaxf(a,b*.9f)+c;}

static f facep(int k,f x,f y,f g){ // черты лица: 1 = чёрная линия
 if(x>5)return 0;f d=0,ax=fabsf(x);
 if(k==0){f op=ss(.35f,.75f,PP);f ex=ax-.215f,ey=y-.075f;f lid=ey+.35f*ex*ex*2; // глаза королевы
  f R=.115f;if(fabsf(ex)<R){f up=.062f*op*(1-ex*ex/(R*R)),lo=-.045f*(1-ex*ex/(R*R));if(ey<up+.026f&&ey>up-.012f)d=1;if(ey<lo+.008f&&ey>lo-.012f)d=1;if(ey<up&&ey>lo&&op>.3f){if(hypotf(ex-.01f,ey-.005f)<.046f)d=1;else return -1;}if(op<.3f&&ey<lo+.03f&&ey>lo-.012f)d=1;}(void)lid;
  f by=y-.245f+.9f*(ax-.2f)*(ax-.2f)*2-.12f*(.2f-ax)*0;if(fabsf(by)<.020f&&ax>.09f&&ax<.36f)d=1;
  if(ax<.115f&&fabsf(y+.325f-.10f*ax*ax*20+.03f)<.018f)d=1;if(ax<.10f&&y<-.30f&&y>-.375f&&fabsf(y+.33f)<.04f*(1-ax*8))d=1;
  if(ax>.02f&&ax<.055f&&fabsf(y+.175f)<.012f)d=1;return d;}
 // горожане
 f ey=y-.03f,ex=ax-.165f;int kid=k==3;f r=kid?.070f:.056f;
 if(hypotf(ex,ey)<r)d=1;if(hypotf(ex+.02f,ey-.025f)<.020f)d=-1;
 if(!kid&&fabsf(ey)<.075f&&fabsf(ex)<.095f&&d==0&&fabsf(hypotf(ex,ey*1.35f)-.092f)<.012f)d=1;
 if(fabsf(y-(kid?.165f:.155f)+(k==2?-.25f:.35f)*(ax-.165f)*(k==2?1:0)+.8f*ex*ex)<(k==2?.032f:.015f)&&fabsf(ex)<.10f)d=1;
 if(k!=2){f m=y+.265f-1.1f*x*x*(kid?2.2f:1.4f);if(fabsf(m)<.017f&&ax<(kid?.13f:.12f))d=1;}
 if(kid&&ax>.24f&&ax<.33f&&fabsf(y+.11f)<.03f&&h2((int)(x*40+50),(int)(y*40+50))>.5f)d=1;
 if(d!=0&&h2((int)floorf(x*42+90),(int)floorf(y*42+90))<g*1.05f)return 0;return d;}
typedef struct{V a,b,ta,tb;f fa,fb;V L,L2;f mx,k;int pt;V lp;int n,loop;f thr;}C;
int main(int c,char**A){
 S=atoi(A[1]);int only=c>2?atoi(A[2]):-1,st=c>3?atoi(A[3]):0,step=c>4?atoi(A[4]):1;
 C z;memset(&z,0,sizeof z);z.mx=5;z.k=12;z.thr=.10f;z.loop=1;
 #define CAM(ax,ay,az,bx,by,bz,f0) z.a=z.b=v(ax,ay,az);z.ta=z.tb=v(bx,by,bz);z.fa=z.fb=f0;
 #define LL(a1,b1,c1,a2,b2,c2) z.L=nrm(v(a1,b1,c1));z.L2=nrm(v(a2,b2,c2));
 switch(S){
 case 0:CAM(-1.2f,1.0f,6.2f,.25f,2.35f,-2,.44f)z.fb=.50f;z.b=v(-.5f,1.0f,3.4f);z.tb=v(.35f,2.1f,-3);LL(-.78f,.52f,.36f,-1,.4f,.3f)z.mx=12;z.k=40;z.n=168;z.loop=24;break;
 case 1:CAM(-.35f,1.15f,5.6f,.0f,1.42f,0,.42f)LL(-.55f,.75f,.55f,1,.4f,-.5f)z.mx=7;z.k=60;z.n=0;z.loop=36;break;
 case 2:CAM(-.1f,.40f,7.6f,.0f,.40f,0,.265f)z.b=v(-.1f,.55f,7.2f);z.tb=v(0,.62f,0);z.fb=.205f;LL(-.72f,.55f,.62f,1,.4f,-.5f)z.n=96;z.loop=24;break;
 case 3:CAM(-.3f,.9f,4.6f,.1f,-.65f,0,.24f)z.b=v(-.6f,1.9f,8.6f);z.tb=v(.05f,-.45f,-.5f);z.fb=.27f;LL(-.62f,.62f,.62f,1,.3f,-.5f)z.k=90;z.n=120;z.loop=1;break;
 case 4:CAM(-.15f,1.55f,6.2f,.10f,1.15f,0,.30f)z.tb=v(.12f,1.45f,0);z.fb=.31f;LL(.5f,.55f,-.4f,.9f,.5f,-.3f)z.mx=4;z.k=30;z.n=168;z.loop=24;break;
 case 5:CAM(0,.10f,7.6f,0,-.08f,0,.255f)LL(-.62f,.55f,.72f,1,.4f,-.5f)z.mx=2.2f;z.n=180;z.loop=12;break;
 case 6:CAM(.15f,1.25f,4.6f,0,1.75f,-4,.46f)z.b=v(.15f,1.25f,3.7f);LL(.35f,.75f,-.45f,.5f,.6f,-.6f)z.mx=7;z.k=40;z.n=150;z.loop=1;break;
 case 7:CAM(-1.2f,1.0f,6.2f,.25f,2.25f,-2,.50f)z.b=v(-.6f,.85f,4.2f);z.tb=v(.3f,2.0f,-3);LL(-.78f,.52f,.36f,-1,.4f,.3f)z.mx=14;z.k=40;z.n=144;z.loop=1;break;
 case 8:CAM(-.35f,.75f,4.2f,.05f,.05f,0,.30f)z.b=v(-.35f,.65f,4.0f);z.tb=v(-.05f,.05f,0);z.fb=.23f;LL(-.7f,.75f,.45f,1,.35f,-.55f)z.n=96;z.loop=16;break;
 case 9:CAM(0,1.15f,7.5f,.12f,1.06f,0,.178f)LL(.10f,.80f,.50f,-1,.35f,-.4f)z.k=40;z.n=0;z.loop=60;break;
 case 10:CAM(-.2f,1.25f,7.2f,.22f,1.85f,0,.30f)LL(-.60f,.62f,.58f,1,.4f,-.5f)z.mx=6;z.k=40;z.n=0;z.loop=32;break;
 case 11:CAM(0,5.4f,1.5f,0,-.6f,.02f,.30f)z.b=v(0,4.5f,1.15f);z.tb=v(.04f,-.6f,-.02f);z.fb=.235f;LL(-.42f,.85f,-.32f,.7f,.6f,.3f)z.mx=6;z.k=24;z.n=144;z.loop=24;break;
 case 12:CAM(-.2f,.1f,6.4f,.10f,-.02f,0,.255f)LL(-.70f,.62f,.55f,1,.35f,-.5f)z.mx=3;z.n=120;z.loop=24;break;
 case 13:CAM(-.25f,.55f,7.2f,.10f,.12f,0,.29f)z.b=v(-.25f,.6f,7.2f);z.tb=v(.05f,.35f,0);z.fb=.245f;LL(-.80f,.62f,.55f,1,.35f,-.55f)z.n=132;z.loop=24;break;
 case 14:CAM(-.1f,1.55f,4.8f,.05f,.35f,-5,.36f)z.tb=v(.15f,-.15f,-6);z.fb=.33f;LL(-.55f,.55f,.35f,.8f,.5f,-.5f)z.mx=8;z.k=40;z.n=150;z.loop=1;break;
 default:CAM(-.1f,.95f,7.4f,-.22f,1.08f,0,.075f)z.b=v(-.1f,.75f,7.4f);z.tb=v(0,.42f,0);z.fb=.235f;LL(-.45f,-.42f,.85f,.95f,.75f,-.35f)z.mx=2.6f;z.pt=1;z.lp=v(-2.6f,1.7f,3.0f);z.n=120;z.loop=24;}
 int tot=z.n+z.loop;if(only==-2){printf("%d %d\n",tot,z.n);return 0;}
 static const f B[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};
 for(int F=0;F<tot;F++){if(only>=0&&F!=only)continue;if(only==-1&&F%step!=st)continue;
 PP=z.n?cl((f)F/z.n,0,1):1;T=6.28318f*(F-z.n)/z.loop;if(z.loop==1)T=0;
 f e=PP*PP*(3-2*PP);if(S==2)e=ss(0,1,PP);V ro=add(mul(z.a,1-e),mul(z.b,e)),ta=add(mul(z.ta,1-e),mul(z.tb,e));f fov=mix(z.fa,z.fb,e);V L=z.L,L2=z.L2;
 int out3d=S==0||S==1||S==4||S==6||S==7||S==14;
 V w=nrm(sub(ta,ro)),u=nrm(crs(w,v(0,1,0))),q=crs(u,w);
 static f val[N][N],dep[N][N];static int idm[N][N];
 V os=v(0,0,0);if(S==4){map(ro);os=sub(ORB,ro);f zz=dot(os,w);os=v(dot(os,u)/zz/fov,dot(os,q)/zz/fov,0);}
 for(int Y=0;Y<N;Y++)for(int X=0;X<N;X++){
  f sum=0,dm=0;int cnt[32]={0};
  for(int k=0;k<SS*SS;k++){f sX=((X+(k%SS+.5f)/SS)/N*2-1)*fov,sY=-((Y+(k/SS+.5f)/SS)/N*2-1)*fov;V rd=nrm(add(w,add(mul(u,sX),mul(q,sY))));f xx=sX/fov,yy=sY/fov;
   f t=out3d?.4f:(S==8||S==11||S==3)?1.5f:3;f far=S==6?22:S==14?26:out3d?24:S==9?16:14;int id=SKY;for(int i=0;i<200;i++){f d=map(add(ro,mul(rd,t)));if(d<.0012f*(1+t*.2f)){id=ID;break;}t+=d*.9f;if(t>far)break;}
   f gu=GU,gv=GV;int gk=GK;f vl;
   if(id==SKY){
    if(S==0){f cc=fbm(xx*1.6f+3,yy*4+1);vl=mix(1.2f,.45f,ss(.62f,.74f,cc)*ss(.0f,.5f,yy));}
    else if(S==7){f cc=fbm(xx*2.2f+yy*.8f+7,yy*7+2);vl=mix(1.2f,.30f,ss(.35f,1.05f,yy+.5f*(cc-.5f)));}
    else if(S==4){f r=hypotf(xx-os.x,yy-os.y);f R=mix(3.2f,.62f,ss(.22f,.92f,PP));vl=1.2f*ss(R,R*.55f,r);}
    else if(S==6){f r=hypotf(xx-.42f,yy-.66f);vl=r<.115f?1.2f:.30f*ss(.55f,.1f,r);if(h2(X*3+k*0,Y*5)>.994f&&yy>.2f)vl=1.2f;}
    else if(S==14){f r=hypotf(xx+.55f,yy-.70f);vl=r<.10f?1.2f:0;if(h2(X*3,Y*5)>.993f)vl=1.2f;}
    else if(S==9)vl=mix(1.2f,.42f,ss(.45f,1.0f,yy+.7f*(fbm(xx*1.4f+2,yy*5)-.5f)));
    else if(S==3||S==5||S==15)vl=0;
    else if(S==12)vl=0;
    else if(S==2)vl=1.3f;
    else vl=1.3f;
   }else{
    V p=add(ro,mul(rd,t)),n=grad(p);V r=sub(rd,mul(n,2*dot(rd,n)));V ll=L;if(z.pt)ll=nrm(sub(z.lp,p));if(S==4&&PP>.4f){V o=sub(ORB,p);}
    f df=fmaxf(dot(n,ll),0),sh=0;if(df>0)sh=shadow(add(p,mul(n,.012f)),ll,z.mx,z.k);if(S==11&&p.y<-1){ll=nrm(v(-.55f,.75f,-.35f));df=fmaxf(dot(n,ll),0);sh=1;}f a=ao(p,n);f rim=powf(1-fmaxf(-dot(n,rd),0),2.2f)*fmaxf(dot(n,L2),0);f lit=df*sh;
    if(S==4){V o=nrm(sub(ORB,p));f g=ss(.4f,1,PP);lit=mix(lit,fmaxf(dot(n,o),0)*1.3f,g);f back=fmaxf(-dot(n,rd),0);lit=mix(fmaxf(lit,.35f+.4f*back),lit,g*.95f);}
    int night=S==6||S==14;
    switch(id){
     case METAL:{f e2=env(r);f sp=powf(fmaxf(dot(r,ll),0),18);f sc=S==9||S==10||S==14;vl=(e2*.75f+.25f*lit)*mix(.25f,1,sh>.3f||e2>.95f)*mix(.4f,1,a)+sp*sh*1.2f+rim*2.6f;if(sc)vl=S==9?(lit>.42f?1.1f:lit*.9f)+sp*sh:lit*1.25f+sp*sh*1.3f+rim*(S==14?2.2f:.8f)+.03f;if(S==14)vl*=.75f;vl*=1.05f;
      if(S==11){V r2=v(r.x,-r.z,r.y);f e3=env(r2);vl=lit*.55f+e3*.6f;}
      if(S==12){f g=ss(.0f,.5f,(p.y-mix(1.75f,-1.9f,PP))*2+.6f*(fbm(p.x*3,p.y*3)-.5f));vl=mix(vl,.36f+.14f*(vl>.5f)-.30f*(1-a),g);}break;}
     case PLATE:{f e2=env(r);vl=e2*.6f+.45f*lit+.25f;vl*=mix(.4f,1,a);f rr=hypotf(gu,gv),an=atan2f(gu,gv);f crown=0; // герб: корона над барабаном
       {f x=gu,y=gv-.10f;if(fabsf(x)<.20f&&y>-.09f&&y<.02f+.15f*fabsf(cosf(x*15.7f)))crown=1;if(fabsf(x)<.17f&&y>-.055f&&y<-.03f)crown=0;y=gv+.17f;if(fabsf(x)<.17f&&fabsf(y)<.11f){crown=1;f zg=fabsf(x*6-roundf(x*6))*2;if(fabsf(y)<.07f&&fabsf(zg*.14f-.07f-y)>.03f)crown=0;}}
       (void)rr;(void)an;if(crown&&h2((int)floorf(gu*40+90),(int)floorf(gv*40+90))>=ss(.10f,.80f,PP)*1.02f)vl=0;
       f g=ss(.0f,.5f,(p.y-mix(1.75f,-1.9f,PP))*2+.6f*(fbm(p.x*3,p.y*3)-.5f));vl=mix(vl,vl>.2f?.44f:.0f,g);break;}
     case DARK:vl=lit*.30f+rim*1.3f;if(S==11)vl=lit*.45f*ss(-2.6f,-.2f,p.y);break;
     case CLOTH:vl=lit*(S==15?(p.y>.0f?.24f:.42f):S==5?.55f:.38f)*a+rim*(S==15?.9f:S==14?2.0f:1.7f);if(S==9)vl=lit*.32f;break;
     case PAT:{f g=S==4?ss(.35f,.95f,PP):S==5?ss(.0f,.3f,PP):0;f pt=pat(gk,gu,gv);if(g>0&&h2((int)floorf(gu*4),(int)floorf(gv*4+gu))<g)pt=1;f lt=S==4?lit:(.30f+.85f*lit)*mix(.5f,1,a);if(S==1){f bk=fmaxf(-dot(n,ll),0);lt=.42f+.6f*fmaxf(lit,bk*.6f);}vl=pt>.5f?lt*1.15f:lt*.10f;if(S==5)vl=pt>.5f?lit*1.1f:0;vl+=rim*.8f;break;}
     case FACE:{f g=gk?ss(.06f+(gk-1)*.31f,.30f+(gk-1)*.31f,PP):0;f m=facep(gk,gu,gv,g);vl=(gk==0?.16f+lit*1.25f:.10f+lit*1.2f)*mix(.35f,1,a);if(m>.5f)vl=0;if(m<-.5f)vl=1.2f;if(gk)vl=mix(vl,vl*.80f,g);vl+=rim*1.0f;break;}
     case HAIR:{vl=lit*.55f*a+rim*1.6f;f sp=powf(fmaxf(dot(r,ll),0),8);vl+=sp*sh*.9f;break;}
     case MAIL:{f ax=atan2f(p.x,p.z)*13,yy2=p.y*13;f m=sinf(ax*2+(((int)floorf(yy2))&1)*3.14f)*.5f+.5f;f fy=yy2-floorf(yy2);vl=lit*1.7f*(m>.35f&&fy>.28f)*a;if(S==5)vl=lit*1.1f;if(S==9||S==10||S==14)vl=lit*.6f;break;}
     case SKIN:vl=S==15?(powf(lit,1.5f)*.95f+.20f)*mix(.0f,1,a)+rim*.8f:(lit*1.2f+.12f)*mix(.35f,1,a)+rim;break;
     case BEARD:vl=(S==15?lit*1.35f+.16f:lit*1.45f+.12f)*mix(S==15?.05f:.3f,1,a)+rim*1.2f;if(S==14)vl=n.y>.25f?.95f:.05f;break;
     case STONE:vl=(lit*1.6f+.06f)*mix(.4f,1,a);vl*=.8f+.4f*fbm(p.x*5+p.z*3,p.y*5);if(S==0||S==7){f fg=ss(6,19,t);vl=mix(vl,.62f+.3f*vl,fg);}if(S==4)vl=(.15f+lit*.95f)*mix(.4f,1,a);if(night)vl=lit*.35f+rim;break;
     case HOUSE:if(night){vl=lit*.16f+rim*.6f;f al,hh=p.y;int key;f gx=.80f,gy=.92f;if(S==14){al=gu;hh=gv;if(fabsf(al)<.40f&&fabsf(al)>.10f&&hh>.18f&&hh<.56f&&dot(n,rd)<-.25f)vl=1.2f;}
        else if(fabsf(n.x)>.6f||n.z>.6f){al=fabsf(n.x)>.6f?p.z:p.x;f cu=al/gx,cv2=(hh-.12f)/gy;int iu=floorf(cu),iv=floorf(cv2);cu-=iu;cv2-=iv;key=h2(iu*7+gk*31,iv*13+(fabsf(n.x)>.6f))*1000;if(cu>.24f&&cu<.76f&&cv2>.28f&&cv2<.80f&&iv<3){f off=.05f+.72f*key/1000.f;int lastw=gk==1&&iv==2&&fabsf(n.x)<=.6f&&iu==1;if(lastw)off=.97f;int on=PP<off;int bar=fabsf(cu-.5f)<.045f||fabsf(cv2-.54f)<.045f;vl=on?(bar?0:1.2f):(bar?.0f:.0f);if(!on&&(cu<.29f||cu>.71f||cv2<.33f||cv2>.75f))vl=.30f;}}}
       else{vl=.25f+lit*1.1f;f cu=p.x*1.7f;cu-=floorf(cu);if(n.z>.5f&&cu>.3f&&cu<.62f&&p.y>.55f&&p.y<.95f)vl=0;f fg=ss(6,19,t);vl=mix(vl,.7f+.3f*vl,fg);}break;
     case SKYL:{f g=ss(.3f,.95f,PP);vl=mix(.55f,.0f,g)+rim*g*1.2f+(1-g)*.25f*(n.y>.4f);break;}
     case GROUND:vl=S==6?.02f+lit*.30f*(fbm(p.x*6,p.z*4)>.42f):mix(.10f,1.2f,sh)*(.75f+.6f*df);if(S==6){f gx2=p.x*3,gz=p.z*2+.5f*((int)floorf(gx2)&1);gx2-=floorf(gx2);gz-=floorf(gz);vl=lit*.55f*(gx2>.18f&&gz>.18f);}else if(S==0){vl=mix(vl,1.1f,ss(7,18,t));}break;
     case SNOW:vl=S==7?mix(.10f,1.25f,sh)*(.75f+.8f*df):(lit*1.75f+.07f)*mix(.5f,1,a);if(S==7)vl=mix(vl,1.1f,ss(7,18,t));if(S==9||S==10||S==8)vl=mix(.12f,1.2f,sh)*(.55f+.9f*df)*mix(.6f,1,a);if(S==11)vl=.55f+.5f*lit;if(S==14)vl=(lit*1.5f+.05f);break;
     case WOOD:vl=lit*1.25f*a+rim*1.6f;if(S==0){vl=.10f+lit*.75f;f y=p.y*9;y-=floorf(y);if(t<14&&y<.3f)vl*=.4f;vl=mix(vl,.35f+.5f*vl,ss(8,19,t));}if(night)vl=lit*.45f+rim*.8f;if(S==9){vl=lit*.35f;if(p.z<-2)vl=.05f+.2f*lit;}if(S==10)vl=lit*.8f;if(S==3)vl=lit*.22f;break;
     case EYE:{V h=sub(p,v(0,.95f,0));h=rz(h,.10f);h=rx(h,.10f+.03f*sinf(T));h=ry(h,-.25f);f ex=h.x<0?-.25f:.25f;f lk=.02f*sinf(T);f rr=hypotf(h.x-ex-lk-.02f,h.y-.17f);vl=rr<.082f?0:1.2f;if(rr>.165f)vl=0;if(hypotf(h.x-ex+.02f,h.y-.20f)<.022f)vl=1.5f;break;}
     case FIG:vl=rim*1.0f;break;
     case LIT:{f fr=fbm(p.x*9+T*.0f,p.y*9);vl=1.25f;if(-dot(n,rd)>.45f&&pat(((int)floorf((p.x+9)*3.5f)+(int)floorf((p.y+9)*3.5f)*3)%7,p.x*13,p.y*13)<.5f&&fr>.25f)vl=.0f;break;}
     case HOLE:vl=0;if(S==8||S==11){f op=S==8?ss(.40f,.62f,PP):(gk==2?ss(.70f,.95f,PP):0);f ax=fabsf(gu);f bl=S==8?1:1;if(op>.05f&&ax>.14f&&ax<.40f&&fabsf(gv-.13f)<.050f*op*bl*sqrtf(fmaxf(0,1-powf((ax-.27f)/.13f,2))))vl=1.25f;if(S==8&&op>.6f&&hypotf(ax-.27f,gv-.13f)<.022f)vl=0;}break;
     default:vl=0;}
    dm+=t;
   }
   if(id==SKY)dm+=30;cnt[id]++;sum+=cl(vl,0,1.25f);
  }
  int b=0;for(int i=1;i<32;i++)if(cnt[i]>cnt[b])b=i;val[Y][X]=sum/(SS*SS);idm[Y][X]=b;dep[Y][X]=dm/(SS*SS);
 }
 static unsigned char out[N][N];
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){f zz=val[y][x];zz=ss(.13f,.80f,zz);if(zz<.08f)zz=0;if(zz>.90f)zz=1;out[y][x]=zz>(B[(y&3)*4+(x&3)]+.5f)/16;}
 for(int y=0;y<N-1;y++)for(int x=0;x<N-1;x++){f a=dep[y][x];for(int k=0;k<2;k++){int X=x+(k==0),Y=y+(k==1);f b=dep[Y][X];int i1=idm[y][x],i2=idm[Y][X];int same=i1==i2;f th=out3d?.40f+.05f*fminf(a,b):(same?(S==13?.16f:.45f):.09f);
   if(fabsf(a-b)>th&&!(i1==SNOW&&i2==SNOW)&&!(i1==GROUND&&i2==GROUND)){f m=(val[y][x]+val[Y][X])*.5f;int near=a<b;if(val[y][x]>.62f&&val[Y][X]>.62f){if(near)out[y][x]=0;else out[Y][X]=0;}
    else if(m<.13f&&!(i1==HOLE||i2==HOLE)&&!(S==0||S==7)&&!((S==9||S==10)&&(i1==SKY||i2==SKY))&&!(S==15&&(i1==SKIN||i1==BEARD))){if(near)out[y][x]=1;else out[Y][X]=1;}}}}
 char fn[64];sprintf(fn,"o/%02d_%03d.raw",S,F);FILE*fp=fopen(fn,"wb");fwrite(out,1,N*N,fp);fclose(fp);}
}
