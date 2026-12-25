s=open('s.c').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b,n)
# ---- мельник сверху
r("if(k==6){U(cylY(sub(h,v(0,.14f,0)),.46f","if(k==7){U(ell(sub(h,v(0,.17f,-.03f)),v(.34f,.20f,.33f)),BEARD);U(box(sub(h,v(0,.13f,.28f)),v(.20f,.03f,.12f),.02f),HAIR);U(cap(v(fabsf(h.x),h.y,h.z),v(.02f,-.10f,.30f),v(.17f,-.22f,.24f),.05f,.03f),HAIR);f ap=bd-.03f;ap=fmaxf(ap,fmaxf(fabsf(b.x)-.24f,-b.z));U(ap,APRON);}\n  if(k==6){U(cylY(sub(h,v(0,.14f,0)),.46f")
r("U(bd,k==0?MAIL:k==3?STRIPE:k==2?PAT:CLOTH);","U(bd,k==0?MAIL:k==3?STRIPE:k==2?PAT:k==7?BEARD:CLOTH);")
r(".105f,.095f),k==0?METAL:k==2?SKIN:k==4?SKIN:k==3?STRIPE:CLOTH)",".105f,.095f),k==0?METAL:k==2?SKIN:k==4?SKIN:k==3?STRIPE:k==7?BEARD:CLOTH)")
helpers=r'''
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
'''
r("static f thing(V p,int k,int*o){",helpers+"static f thing(V p,int k,int*o){")
cases=r'''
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
'''
r(" }\n *o=id;return d;}\nstatic f sprite3",cases+" }\n *o=id;return d;}\nstatic f sprite3")
r("if(big&&(S<30))","if(big&&(S<30||S>=40&&!(S>40&&S<49)))")
r("case ROOF:{f y=p.y*5;","case ROOF:{f y=(S==51?-p.z*3:p.y*5);")
r("case STONE:vl=.30f+.85f*lit;","case STONE:vl=.30f+.85f*lit;if(S==40){f y=p.y*3.4f,u=atan2f(p.x,p.z)*7+.5f*((int)floorf(y)&1);y-=floorf(y);u-=floorf(u);if(y<.14f||u<.08f)vl=.08f;}")
r("default:vl=.5f;}\n    dm+=t;}","default:vl=.5f;}if(S>40&&S<49&&id==SNOW)vl=.9f;\n    dm+=t;}") 
# ---- портрет мельника
r(" *o=id;return d;}\nstatic int PORT=0;",r''' if(k==5){f ca=ell(sub(h,v(-.03f,.36f,-.02f)),v(.64f,.36f,.60f));ca=fmaxf(ca,-(h.y-.30f));ca=smin(ca,ell(sub(h,v(.10f,.58f,-.05f)),v(.66f,.17f,.56f)),.10f);U(ca*.8f,BEARD);U(box(rx(sub(h,v(0,.34f,.56f)),.25f),v(.40f,.035f,.20f),.03f),HAIR);
  U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.235f,.62f),v(.20f,-.30f,.55f),.075f,.065f)-.012f*sinf(h.x*44),BEARD);U(cap(v(fabsf(h.x),h.y,h.z),v(.20f,-.30f,.55f),v(.30f,-.62f,.44f),.065f,.025f)-.010f*sinf(h.y*40),BEARD);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.52f,.10f,-.05f)),v(.10f,.24f,.22f))-.01f*sinf(h.y*40),BEARD);
  U(ell(sub(h,v(0,-.80f,.16f)),v(.40f,.15f,.30f))-.02f*sinf(h.x*16),SNOW);f ap=ell(c,v(w+.07f,1.15f,.80f));ap=fmaxf(ap,fmaxf(fabsf(c.x)-.55f,-c.z));ap=fmaxf(ap,c.y-.62f);U(ap*.7f,SNOW);for(int s2=-1;s2<=1;s2+=2)U(fmaxf(ell(c,v(w+.085f,1.165f,.815f)),fabsf(fabsf(c.x)-.48f)-.06f)*.7f,SNOW);}
 *o=id;return d;}
static int PORT=0;''')
r("f by=y-(k==1?.20f","if(k==5){if(fabsf(ey+.085f-.4f*ex*ex*4)<.013f&&fabsf(ex)<.10f)return 1;if(fabsf(y-.40f)<.012f&&ax<.22f)return 1;}\n f by=y-(k==1?.20f")
r("k==4?.030f:.017f","k==4||k==5?.030f:.017f");r("return k==4?-1:1;","return k==4||k==5?-1:1;")
r(":k==0?-.18f*(ax-.2f):.0f)",":k==0?-.18f*(ax-.2f):k==5?-.34f*(ax-.2f):.0f)")
r("f d=map(add(ro,mul(rd,t)));if(d<.002f)","f d=map(add(ro,mul(rd,t)));if(d<.002f)")
# ---- вид прямо, серые картинки для коридоров
bmode=r'''
static f figw(V p,int*o){return man(ry(p,S==79?3.1416f:0),0,0,.04f,o);}
static f mapb(V p){return S==78||S==79?figw(p,&ID):thing(p,S,&ID);}
'''
r("static f map(V p){return PORT?port(p,S,&ID):sprite3(p);}",bmode+"static f map(V p){return PORT==2?mapb(p):PORT?port(p,S,&ID):sprite3(p);}")
r(" S=atoi(A[2]);DIR=atoi(A[3]);",r''' if(A[1][0]=='b'){PORT=2;S=atoi(A[2]);W=atoi(A[3]);H=atoi(A[4]);f sc=atof(A[5]);V L=nrm(v(-.55f,.60f,.75f)),L2=nrm(v(1,.35f,-.35f)),rd=nrm(v(0,-.10f,-1));
  for(int Y=0;Y<H;Y++)for(int X=0;X<W;X++){f sum=0;int hit=0;for(int k=0;k<9;k++){f sx=(X+(k%3+.5f)/3-W*.5f)/sc,sy=(H-2-(Y+(k/3+.5f)/3))/sc;V ro=v(sx,sy+.4f,4);f t=0;int id=SKY;for(int i=0;i<170;i++){f d=map(add(ro,mul(rd,t)));if(d<.003f){id=ID;break;}t+=d*.85f;if(t>9)break;}if(id==SKY)continue;hit++;V p=add(ro,mul(rd,t)),n=grad(p);f df=fmaxf(dot(n,L),0),sh=df>0?shadow(add(p,mul(n,.015f)),L,2.5f,18):0,lit=df*sh,a=ao(p,n),rim=powf(1-fmaxf(-dot(n,rd),0),2)*fmaxf(dot(n,L2),0),vl=0;V r=sub(rd,mul(n,2*dot(rd,n)));
    switch(id){case METAL:vl=S>=78&&S<80?env(r)*.55f+.18f*lit+rim*2:env(r)*.7f+.45f*lit+.12f;break;case HOLE:vl=0;break;case DARK:vl=.06f+.22f*lit+rim;break;case CLOTH:case MAIL:vl=.10f+.35f*lit+rim*1.6f;break;case SNOW:case LIT:vl=.45f+.7f*lit;break;case BEARD:vl=(.18f+.95f*lit)*mix(.4f,1,a);{f y=p.y*26,x=p.x*26;if(((int)floorf(x)+(int)floorf(y))&1)vl*=.86f;}break;case WOOD:{f y=(S==76||S==74?p.y*9+p.x*2:p.x*5+sinf(p.y*3)*.6f)*2;y-=floorf(y);vl=(.14f+.70f*lit)*(y<.18f?.55f:1)*mix(.4f,1,a);break;}case DOOR:case WALL:{f x=p.x*4.5f;x-=floorf(x);vl=x<.10f?0:(.12f+.55f*lit)*mix(.4f,1,a);break;}case STONE:vl=(.2f+.7f*lit)*mix(.4f,1,a);break;default:vl=.3f*lit;}sum+=cl(vl,0,1);}
   out[Y][X]=hit>=5?1+(int)(253*cl(sum/hit,0,1)):0;}
  static unsigned char q[256][256];memcpy(q,out,sizeof q);for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(q[y][x]){if(!x||!y||x==W-1||y==H-1)continue;if(!q[y][x-1]||!q[y][x+1]||!q[y-1][x])out[y][x]=1;}
  FILE*fo=fopen(A[6],"wb");for(int y=0;y<H;y++)fwrite(out[y],1,W,fo);fclose(fo);return 0;}
 S=atoi(A[2]);DIR=atoi(A[3]);''')
r('const f Y0=5;','const f Y0=9;');r('t>22)break','t>40)break');r('i<220;i++){V p=add(ro','i<420;i++){V p=add(ro')
open('s2.c','w').write(s)
