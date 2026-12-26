s=open('s2.c').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b,n)
# ---- новые человечки: 8 монах, 9 девочка, 10 королева, 11 красильщик
r("k==4?1.10f:k==5?.92f:1;p=mul","k==4?1.10f:k==5?.92f:k==9?.66f:1;p=mul")
r("k==7?BEARD:CLOTH);if(k==2||k==4)","k==7||k==8||k==9?BEARD:k==10?PAT:CLOTH);if(k==2||k==4||k==11)")
r("k==3?STRIPE:k==7?BEARD:CLOTH);U(len(sub(b,hnd))","k==3?STRIPE:k==7||k==8?BEARD:k==9||k==11?SKIN:CLOTH);U(len(sub(b,hnd))")
r("  if(k==7){U(ell(sub(h,v(0,.17f,-.03f))",r'''  if(k==8){f hoo=ell(sub(h,v(0,.05f,-.05f)),v(.39f,.42f,.37f));hoo=fmaxf(hoo,-ell(sub(h,v(0,-.02f,.27f)),v(.23f,.29f,.35f)));U(hoo*.8f,BEARD);U(cap(h,v(0,.34f,-.12f),v(0,.44f,-.40f),.14f,.05f),BEARD);f be2=fmaxf(fabsf((hypotf(b.x,b.z*1.12f)-.325f))-.03f,fabsf(b.y-.52f)-.035f);U(be2,DARK);U(cap(b,v(.12f,.52f,.30f),v(.14f,.18f,.36f),.03f,.03f),DARK);}
  if(k==9){f ha=ell(sub(h,v(0,.10f,-.04f)),v(.345f,.33f,.34f));ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.30f,-.05f,-.02f),v(s*.50f,-.42f,.04f),.095f,.055f)-.015f*sinf(h.y*40),HAIR);}
  if(k==10){f ha=ell(sub(h,v(0,.08f,-.05f)),v(.345f,.36f,.34f));ha=fmaxf(ha,-ell(sub(h,v(0,-.06f,.26f)),v(.24f,.29f,.32f)));U(ha*.8f,HAIR);for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.28f,-.05f,.06f),v(s*.26f,-.66f,.22f),.08f,.055f)-.015f*sinf(h.y*40),HAIR);{V c=sub(h,v(0,.32f,0));f rr=hypotf(c.x,c.z),a=atan2f(c.x,c.z);f k3=fmaxf(fabsf(rr-.25f)-.028f,fabsf(c.y-.02f-.05f*cosf(a*6))-.07f-.05f*cosf(a*6));U(k3*.7f,METAL);}f sk=(hypotf(b.x,b.z*1.05f)-mix(.56f,.24f,ss(.02f,.80f,b.y)))*.7f;sk=fmaxf(sk,fmaxf(b.y-.86f,.02f-b.y));if(sk<d){d=sk;id=PAT;}}
  if(k==11){f ha=ell(sub(h,v(0,.12f,-.06f)),v(.33f,.31f,.33f))-.02f*sinf(h.x*22)*sinf(h.z*22);ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.8f,HAIR);f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.25f-.02f*sinf(h.x*30))*.7f;be=fmaxf(be,fmaxf(h.y+.10f,-h.y-.34f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);}
  if(k==7){U(ell(sub(h,v(0,.17f,-.03f))''')
helpers=r'''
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
'''
r("static f thing(V p,int k,int*o){",helpers+"static f thing(V p,int k,int*o){")
cases=r'''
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
'''
i=s.index(" }\n *o=id;return d;}\nstatic f sprite3");s=s[:i]+cases+s[i:]
# камень с кладкой у церкви
r("if(S==40){f y=p.y*3.4f","if(S==90){f y=p.y*2.6f,u=p.x*1.7f+p.z*1.7f+.5f*((int)floorf(y)&1);y-=floorf(y);u-=floorf(u);if(y<.13f||u<.07f)vl*=.35f;}if(S==40){f y=p.y*3.4f")
# портрет монаха: светлый капюшон, глаза закрыты
r(" if(k==5){f ca=ell(sub(h,v(-.03f",r''' if(k==6){f s=ell(sub(h,v(0,.08f,-.10f)),v(.72f,.84f,.68f));f in=ell(sub(h,v(0,-.06f,.46f)),v(.50f,.66f,.72f));s=fmaxf(s,-in)-.016f*sinf(h.y*12+h.x*5);U(s*.7f,BEARD);U(cap(h,v(0,.72f,-.22f),v(0,.95f,-.62f),.22f,.06f)*.8f,BEARD);U(ell(sub(h,v(0,-.86f,.10f)),v(.62f,.20f,.46f))-.025f*sinf(h.x*13+h.z*6),BEARD);{f ro=fabsf(hypotf(c.x*1.0f,(c.y-.30f)*.72f)-.62f)-.035f-.012f*sinf(atan2f(c.x,c.y)*40);f fr=ell(c,v(w+.05f,1.13f,.79f));U(fmaxf(ro,fabsf(fr)-.05f)*.6f*(c.z>0?1:1)+(c.z>0?0:1.f),WOOD);}}
 if(k==5){f ca=ell(sub(h,v(-.03f''')
r("k==4||k==5?.030f:.017f","k==4||k==5||k==6?.030f:.017f")
r("if(k==5){if(fabsf(ey+.085f","if(k==6){f m=ey-.25f*ex*ex*8+.02f;if(fabsf(m)<.017f&&fabsf(ex)<R)return 1;if(fabsf(y+.36f)<.014f&&ax<.14f)return 1;if(fabsf(y-.22f-.3f*(ax-.2f)*(ax-.2f)*8)<.018f&&ax>.10f&&ax<.32f)return 1;return 0;}\n if(k==5){if(fabsf(ey+.085f")
open('s3.c','w').write(s)
