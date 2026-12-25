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

enum{ROOF=20,WALL,DOOR,DOORM,GLASS,LEAF,STRIPE,APRON,FLAME};
static int DIR=0,FRM=0;static f TW,TH2;
static V ro4(V p,int d){return d==0?p:d==1?v(-p.x,p.y,-p.z):d==2?v(p.z,p.y,-p.x):v(-p.z,p.y,p.x);}
/* ---- человечки ---- */
static f body(V p,int k,f ph,int walk,int*o){
 f d=1e9;int id=0,m;f bob=walk?.035f*fabsf(sinf(ph)):0;f sc=k==3?.80f:k==4?1.10f:k==5?.92f:1;p=mul(p,1/sc);V b=sub(p,v(0,bob,0));if(k==5)b=add(b,v(0,0,-.12f*b.y*b.y*.6f));
 for(int s=-1;s<=1;s+=2){f a=walk?.17f*sinf(ph+(s>0?0:3.14159f)):0;f up=walk?.07f*fmaxf(0,cosf(ph+(s>0?0:3.14159f))):0;U(ell(sub(p,v(s*.15f,.09f+up,a+.03f)),v(.125f,.11f,.17f)),k==0?METAL:DARK);
  f arm=walk?-.16f*sinf(ph+(s>0?0:3.14159f)):0;V hnd=v(s*.40f,.46f,arm+.08f);U(cap(b,v(s*.30f,.86f,0),hnd,.105f,.095f),k==0?METAL:k==2?SKIN:k==4?SKIN:k==3?STRIPE:CLOTH);U(len(sub(b,hnd))-.10f,k==0?METAL:SKIN);}
 f a0=atan2f(b.x,b.z);f lo=k==0||k==3||k==4?.24f:.12f;f bd=(hypotf(b.x,b.z*1.12f)-mix(k==4?.40f:k==2||k==5?.42f:.36f,k==4?.33f:.24f,ss(.1f,.95f,b.y))-(k==1||k==5?.018f*sinf(a0*9):0))*.75f;bd=fmaxf(bd,fmaxf(b.y-.98f,lo-b.y));
 U(bd,k==0?MAIL:k==3?STRIPE:k==2?PAT:CLOTH);if(k==2||k==4){f ap=bd-.022f;ap=fmaxf(ap,fmaxf(fabsf(b.x)-.21f,-b.z));U(ap,k==2?APRON:DARK);}
 if(k==0){U(ell(sub(b,v(0,.78f,0)),v(.33f,.27f,.27f)),METAL);for(int s=-1;s<=1;s+=2)U(ell(sub(b,v(s*.33f,.90f,0)),v(.17f,.13f,.17f)),METAL);
  V c=sub(b,v(0,.6f,-.20f-(walk?.06f:0)));f t=cl((.98f-b.y)/.8f,0,1);f k2=(hypotf(c.x,(c.z+.12f*t*(walk?1.5f:.6f))*1.9f)-mix(.26f,.38f,t)-.02f*sinf(c.x*22+ph))*.5f;k2=fmaxf(k2,fmaxf(b.y-.98f,.20f-b.y));k2=fmaxf(k2,(b.z+.05f)*.7f);U(k2,CLOTH);
  V q=mul(sub(b,v(0,1.29f,.02f)),1/.37f);f hd=helm(q,&m)*.37f;U(hd,m==HOLE?HOLE:METAL);if(b.z>0)U(box(sub(b,v(0,1.345f,.27f)),v(.21f,.032f,.12f),.0f),HOLE);}
 else{V h=sub(b,v(0,1.24f,k==5?.05f:.02f));f hd=ell(h,v(.29f,.32f,.29f));U(hd,SKIN);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.115f,.01f,.275f)),v(.036f,k==5?.016f:.058f,.05f)),HOLE);
  if(k==1){f hoo=ell(sub(h,v(0,.05f,-.05f)),v(.38f,.42f,.36f));hoo=fmaxf(hoo,-ell(sub(h,v(0,.0f,.25f)),v(.25f,.29f,.35f)));U(hoo*.8f,CLOTH);U(cap(h,v(0,.38f,-.1f),v(0,.52f,-.30f),.12f,.04f),CLOTH);
   f be=(hypotf(h.x,(h.z-.17f)*1.2f)-mix(.05f,.22f,ss(-.85f,-.10f,h.y))-.02f*sinf(h.x*34))*.6f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.85f));U(be,BEARD);U(ell(sub(h,v(0,-.05f,.32f)),v(.07f,.07f,.08f)),SKIN);U(len(sub(h,v(-.115f,.02f,.27f)))-.085f,SNOW);U(len(sub(h,v(-.115f,.02f,.34f)))-.045f,HOLE);}
  if(k==2){f sc2=ell(sub(h,v(0,.04f,-.05f)),v(.35f,.38f,.34f));sc2=fmaxf(sc2,-ell(sub(h,v(0,-.03f,.24f)),v(.225f,.25f,.35f)));U(sc2,DARK);U(ell(sub(h,v(0,-.33f,.18f)),v(.15f,.08f,.1f)),DARK);}
  if(k==3){f ha=ell(sub(h,v(0,.10f,-.05f)),v(.36f,.34f,.35f))-.035f*sinf(h.x*20)*sinf(h.y*20)*sinf(h.z*20);ha=fmaxf(ha,-ell(sub(h,v(0,-.10f,.26f)),v(.25f,.26f,.32f)));U(ha*.7f,HAIR);}
  if(k==4){f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.27f-.02f*sinf(h.x*30))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.42f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);U(box(sub(h,v(0,.10f,.27f)),v(.19f,.025f,.05f),.01f),HAIR);}
  if(k==5){f sh=ell(sub(h,v(0,-.02f,-.07f)),v(.38f,.42f,.36f));sh=fmaxf(sh,-ell(sub(h,v(0,-.02f,.22f)),v(.225f,.26f,.35f)));U(sh,CLOTH);f sh2=(hypotf(b.x,b.z)-mix(.46f,.28f,ss(.55f,1.0f,b.y)))*.7f;sh2=fmaxf(sh2,fmaxf(b.y-1.0f,.62f-b.y));U(sh2,CLOTH);}
  if(k==6){U(cylY(sub(h,v(0,.14f,0)),.46f,.025f),STRIPE);U(ell(sub(h,v(0,.18f,0)),v(.28f,.22f,.28f)),STRIPE);f be=(hypotf(h.x,(h.z-.10f)*1.1f)-mix(.12f,.24f,ss(-.5f,-.1f,h.y)))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.5f));U(be,BEARD);U(cap(b,v(.40f,.40f,.15f),v(.78f,1.25f,.55f),.022f,.012f),WOOD);}}
 *o=id;return d*sc;}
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
 *o=id;return d;}
static int PORT=0;
static f map(V p){return PORT?port(p,S,&ID):sprite3(p);}
static V grad(V p){f e=.0035f;f a=map(add(p,v(e,-e,-e))),b=map(add(p,v(-e,-e,e))),c=map(add(p,v(-e,e,-e))),d=map(add(p,v(e,e,e)));return nrm(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static f shadow(V p,V l,f mx,f k){f t=.03f,r=1;for(int i=0;i<70&&t<mx;i++){f d=map(add(p,mul(l,t)));if(d<.0008f)return 0;r=fminf(r,k*d/t);t+=cl(d,.012f,.3f);}return r;}
static f ao(V p,V n){f o=0;for(int i=1;i<=4;i++){f h=.06f*i;o+=(h-map(add(p,mul(n,h))))/(i+.5f);}return cl(1-o*3.2f,0,1);}
static f env(V r){ // студийное отражение для металла
 r=ry(r,.0f);f a=ss(.15f,.35f,-r.x*.75f+r.y*.35f+r.z*.35f);f b=ss(.90f,.96f,r.x*.86f+r.y*.1f-r.z*.45f);f c=ss(.02f,.0f,fabsf(r.y+.22f))*.0f;return fmaxf(a,b*.9f)+c;}


static f fp(int k,f x,f y,int blink){ if(x>5)return 0;f ax=fabsf(x),s=x<0?-1:1;(void)s;f ex=ax-(k==1?.215f:.205f),ey=y-(k==1?.0f:.055f);
 f R=k==1?.115f:k==2?.085f:.10f,H=k==1?.095f:k==2?.045f:k==0?.062f:.05f;f q=1-ex*ex/(R*R);
 if(k==3){f m=ey+.25f*ex*ex*20*.16f-.02f;if(fabsf(m)<.018f&&fabsf(ex)<R)return 1;if(fabsf(ex)<.13f&&fabsf(y-.20f-.5f*(ax-.2f)*.3f)<.016f)return 1;if(fabsf(y+.335f-1.0f*x*x)<.016f&&ax<.16f)return 1;return 0;}
 if(q>0){f up=H*q,lo=-H*.75f*q;if(blink){if(fabsf(ey)<.018f)return 1;}else{if(ey<up+.024f&&ey>up-.010f)return 1;if(ey<lo+.004f&&ey>lo-.014f)return 1;if(ey<up&&ey>lo){f r=k==1?.066f:.046f;if(hypotf(ex+.028f,ey-.028f)<.021f&&k!=2)return -1;return hypotf(ex,ey-.004f)<r?1:-1;}}}
 f by=y-(k==1?.20f:k==2?.165f:.19f)-(k==2?.42f*(ax-.2f):k==4?-.30f*(ax-.2f):k==0?-.18f*(ax-.2f):.0f)+1.0f*ex*ex;if(fabsf(by)<(k==2?.036f:k==4?.030f:.017f)&&fabsf(ex)<(k==2?.17f:.13f))return k==4?-1:1;
 if(k==0){if(fabsf(y+.345f-.9f*x*x)<.017f&&ax<.17f)return 1;if(ax<.10f&&y<-.36f&&y>-.40f&&fabsf(y+.36f)<.035f*(1-ax*8))return 1;}
 if(k==1){if(fabsf(y+.33f-1.4f*x*x)<.017f&&ax<.13f)return 1;if(ax>.24f&&ax<.40f&&fabsf(y+.16f)<.055f&&h2((int)(x*22+50),(int)(y*22+50))>.62f)return 1;}
 return 0;}
static const f B[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};
static f pshade(int id,V p,V n,V rd,f lit,f rim,f a,f gu,f gv,int gk,int fr){V r=sub(rd,mul(n,2*dot(rd,n)));
 switch(id){case FACE:{f m=fp(gk,gu,gv,fr==5);if(m>.5f)return 0;if(m<-.5f)return 1.2f;return (.10f+lit*1.25f)*mix(.30f,1,a)+rim*.9f;}
 case SKIN:return (.10f+lit*1.2f)*mix(.30f,1,a)+rim*.9f;case PAT:return (pat(gk,gu,gv)>.5f?(.16f+lit*1.2f)*mix(.4f,1,a):0)+rim*.8f;case CLOTH:return lit*(S==3?.62f:.45f)*a+rim*1.6f;case DARK:return lit*.25f+rim*1.4f;
 case HAIR:return lit*.50f*a+rim*1.6f+powf(fmaxf(r.y*.6f-r.x*.5f+r.z*.4f,0),6)*.5f;case BEARD:return (.14f+lit*1.45f)*mix(.15f,1,a)+rim;case SNOW:return (.2f+lit*1.3f)*mix(.4f,1,a);case STRIPE:{f y=p.y*0+hypotf(p.x,p.z)*0+atan2f(p.x,p.z)*6;y-=floorf(y);return (.10f+lit*1.0f)*(y<.5f?1:.55f)*mix(.3f,1,a)+rim;}
 case WOOD:return lit*.7f+rim;case METAL:return env(r)*.8f+lit*.4f+rim*1.5f;default:return 0;}}
int main(int c,char**A){ // s id dir frame W H ax ay out  |  p k frame out
 V u=v(1,0,0);static f val[256][256],dep[256][256];static int idm[256][256];static unsigned char out[256][256];int W,H;
 if(A[1][0]=='p'){PORT=1;S=atoi(A[2]);int fr=atoi(A[3]);T=6.28318f*fr/12;W=H=128;V ro=v(-.05f,-.15f,8),ta=v(0,-.30f,0);f fov=.158f;if(S==1)ta.y=-.36f;V w=nrm(sub(ta,ro));V rt=nrm(crs(w,v(0,1,0))),q=crs(rt,w);V L=nrm(v(-.70f,.58f,.68f)),L2=nrm(v(1,.4f,-.5f));
  for(int Y=0;Y<H;Y++)for(int X=0;X<W;X++){f sum=0,dm=0;int cnt[40]={0};for(int k=0;k<9;k++){f sx=((X+(k%3+.5f)/3)/W*2-1)*fov,sy=-((Y+(k/3+.5f)/3)/H*2-1)*fov;V rd=nrm(add(w,add(mul(rt,sx),mul(q,sy))));f t=5;int id=SKY;for(int i=0;i<150;i++){f d=map(add(ro,mul(rd,t)));if(d<.002f){id=ID;break;}t+=d*.9f;if(t>11)break;}f vl=0;f gu=GU,gv=GV;int gk=GK;
    if(id!=SKY){V p=add(ro,mul(rd,t)),n=grad(p);f df=fmaxf(dot(n,L),0),sh=df>0?shadow(add(p,mul(n,.012f)),L,2.4f,14):0;vl=pshade(id,p,n,rd,df*sh,powf(1-fmaxf(-dot(n,rd),0),2.2f)*fmaxf(dot(n,L2),0),ao(p,n),gu,gv,gk,fr);dm+=t;}else dm+=20;cnt[id]++;sum+=cl(vl,0,1.25f);}
   int b=0;for(int i=1;i<40;i++)if(cnt[i]>cnt[b])b=i;val[Y][X]=sum/9;dep[Y][X]=dm/9;idm[Y][X]=b;}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){f z=ss(.13f,.80f,val[y][x]);if(z<.08f)z=0;if(z>.9f)z=1;out[y][x]=z>(B[(y&3)*4+(x&3)]+.5f)/16;}
  for(int y=0;y<H-1;y++)for(int x=0;x<W-1;x++)for(int k=0;k<2;k++){int X=x+!k,Y=y+k;f a=dep[y][x],b=dep[Y][X];if(fabsf(a-b)>.12f){int near=a<b;f m=(val[y][x]+val[Y][X])*.5f;if(val[y][x]>.62f&&val[Y][X]>.62f){if(near)out[y][x]=0;else out[Y][X]=0;}else if(m<.14f){if(near)out[y][x]=1;else out[Y][X]=1;}}}
  FILE*fo=fopen(A[4],"wb");for(int y=0;y<H;y++)fwrite(out[y],1,W,fo);fclose(fo);return 0;}
 S=atoi(A[2]);DIR=atoi(A[3]);FRM=atoi(A[4]);W=atoi(A[5]);H=atoi(A[6]);f ax=atof(A[7]),ay=atof(A[8]);T=FRM>=0?6.28318f*FRM/4:0;if(S>=300&&DIR==9)T=FRM*1.6f;
 const f KZ=.55f;V rd=nrm(v(0,-KZ,-1)),L=nrm(v(-.62f,.72f,.55f));int big=S<200;const f Y0=5;
 for(int Y=0;Y<H;Y++)for(int X=0;X<W;X++){f sum=0,dm=0,shd=0;int cnt[40]={0};
  for(int k=0;k<16;k++){f sx=(X+(k%4+.5f)/4-ax)/16,sy=(ay-(Y+(k/4+.5f)/4))/16;V ro=v(sx,Y0,(Y0-sy)/KZ);f t=0;int id=SKY;for(int i=0;i<220;i++){V p=add(ro,mul(rd,t));if(p.y<-.02f)break;f d=map(p);if(d<.003f){id=ID;break;}t+=d*.85f;if(t>22)break;}f vl=0;f gu=GU,gv=GV;int gk=GK;
   if(id==SKY){V g=v(sx,.0f,-sy/KZ);if(big&&(S<30)){f s=shadow(add(g,v(0,.03f,0)),L,6,60);shd+=s<.5f;}dm+=30;}
   else{V p=add(ro,mul(rd,t)),n=grad(p);f df=fmaxf(dot(n,L),0),sh=df>0?shadow(add(p,mul(n,.02f)),L,3,40):0,lit=df*sh,a=ao(p,n);
    switch(id){case SKIN:vl=1.0f;if(lit<.05f&&n.x>.45f)vl=.5f;break;case HOLE:vl=0;break;case SNOW:vl=1.1f*mix(.6f,1,lit>.02f);break;case BEARD:vl=(.42f+lit)*(sinf(p.x*22+p.y*6)>-.72f?1:.2f);break;case METAL:vl=lit>(S==200?.55f:.30f)?1.1f:(S==200?.10f+.5f*lit:.28f+lit);break;case MAIL:vl=.35f+.4f*lit;break;
     case DARK:vl=lit>.86f?.35f:.04f;break;case CLOTH:vl=.05f+.42f*ss(.45f,1,lit);break;case HAIR:vl=.03f+.40f*ss(.70f,1,lit);break;case APRON:vl=1.1f;break;case LIT:vl=1.25f;break;case FLAME:vl=fbm(p.x*9,p.y*9+S)>.36f?1.25f:0;break;
     case STRIPE:{f y=S>=200?p.y*7:p.y*9;y-=floorf(y);vl=y<.5f?1:.12f;break;}case PAT:vl=S==202?(hypotf((atan2f(p.x,p.z)*3-roundf(atan2f(p.x,p.z)*3))*.9f,p.y*5-roundf(p.y*5))<.28f?0:.95f):pat(gk,gu,gv);break;
     case WALL:{f y=p.y*3.2f;y-=floorf(y);vl=n.z>.5f?.98f:.45f;f q=fbm(p.x*3,p.y*3);if(n.z>.5f){if(y<.14f)vl=.1f;if(q<.27f)vl=.45f;}if(p.y>TW)vl*=1;if(a<.55f)vl*=.35f;break;}
     case ROOF:{f y=p.y*5;f fy=y-floorf(y);f x=p.x*4.4f+.5f*((int)floorf(y)&1);x-=floorf(x);vl=(n.z>0||n.y>.4f)?.30f+.62f*lit:.12f;if(fy<.2f)vl=0;else if(x<.12f)vl*=.2f;if(h2((int)floorf(p.x*4.4f+.5f*((int)floorf(y)&1)),(int)floorf(y))>.80f)vl*=.35f;break;}
     case DOOR:{f x=p.x*5;x-=floorf(x);vl=x<.2f?0:.42f;break;}case DOORM:{f x=p.x*5;x-=floorf(x);f q=fbm(p.x*4+3,p.y*3);vl=q+p.y*.35f>.62f?1.1f:(x<.2f?0:.30f);break;}
     case GLASS:vl=S==35?(p.x+p.y*.7f-floorf((p.x+p.y*.7f)*1.6f)/1.6f<.09f?1:.12f):.06f;break;case LEAF:vl=.10f+.35f*ss(.6f,1,lit);break;
     case WOOD:{f y=S==5?atan2f(p.x,p.z)*4+p.y:(p.y*8);y-=floorf(y);vl=.18f+.95f*lit;if(S==5||S==4){vl=.10f+.8f*lit;if(y<.18f)vl*=.2f;}break;}
     case STONE:vl=.30f+.85f*lit;if(a<.6f)vl*=.4f;break;default:vl=.5f;}
    dm+=t;}
   cnt[id]++;sum+=cl(vl,0,1.2f);}
  int b=0;for(int i=1;i<40;i++)if(cnt[i]>cnt[b])b=i;if(cnt[SKY]>8)b=SKY;int s=16-cnt[SKY];val[Y][X]=s?sum/s:0;idm[Y][X]=b;dep[Y][X]=dm/16;out[Y][X]=b==SKY?(shd>8?3:2):0;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(idm[y][x]!=SKY){f z=val[y][x];f lo=S>=200?.34f:.16f,hi=S>=200?.62f:.84f;z=ss(lo,hi,z);out[y][x]=z>(B[(y&3)*4+(x&3)]+.5f)/16;}
 for(int y=0;y<H-1;y++)for(int x=0;x<W-1;x++)for(int k=0;k<2;k++){int X=x+!k,Y=y+k;if(idm[y][x]==SKY||idm[Y][X]==SKY)continue;f a=dep[y][x],b=dep[Y][X];int same=idm[y][x]==idm[Y][X];if(fabsf(a-b)>(same?.30f:.13f)){int near=a<b;if(val[y][x]>.6f&&val[Y][X]>.6f){if(near)out[Y][X]=0;else out[y][x]=0;}else if(val[y][x]<.22f&&val[Y][X]<.22f&&S!=6&&S!=7){if(near)out[y][x]=1;else out[Y][X]=1;}}}
 static unsigned char o2[256][256];memcpy(o2,out,sizeof out);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(idm[y][x]==SKY){int e=0;if(x&&idm[y][x-1]!=SKY)e=1;if(x<W-1&&idm[y][x+1]!=SKY)e=1;if(y&&idm[y-1][x]!=SKY)e=1;if(y<H-1&&idm[y+1][x]!=SKY)e=1;if(e)o2[y][x]=0;}
 FILE*fo=fopen(A[9],"wb");for(int y=0;y<H;y++)fwrite(o2[y],1,W,fo);fclose(fo);}
