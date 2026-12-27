BODY=r'''
  if(k==21){U(ell(sub(h,v(0,.20f,-.03f)),v(.37f,.26f,.36f))-.02f*sinf(h.x*24)*sinf(h.z*24+h.y*18),HAIR);U(box(sub(h,v(0,.17f,.31f)),v(.17f,.09f,.03f),.03f),HAIR);for(int s=-1;s<=1;s+=2)U(ell(sub(h,v(s*.31f,-.06f,.02f)),v(.09f,.22f,.14f)),HAIR);U(fmaxf(hypotf(h.x,h.y-.20f)-.06f,fabsf(h.z-.35f)-.03f),METAL);
   for(int s=-1;s<=1;s+=2)U(cap(h,v(s*.02f,-.11f,.31f),v(s*.20f,-.30f,.24f),.055f,.03f),BEARD);f cp=(hypotf(b.x,b.z*1.1f)-mix(.52f,.27f,ss(.10f,.98f,b.y))-.02f*sinf(a0*8))*.7f;cp=fmaxf(cp,fmaxf(b.y-.99f,.10f-b.y));U(cp,CLOTH);U(fmaxf(hypotf(hypotf(b.x,b.z)-.25f,b.y-.95f)-.085f,-9),BEARD);U(cap(b,v(.10f,.95f,.30f),v(.02f,.20f,.46f),.035f,.035f),SNOW);
   U(cap(b,v(.48f,.02f,.16f),v(.52f,2.30f,.16f),.030f,.026f),WOOD);U(fmaxf(box(sub(b,v(.70f,2.06f,.16f)),v(.18f,.18f,.02f),0),.10f*sinf(b.y*22)+b.x-.86f),SNOW);}
'''
def body(s):
    i=s.index("static f body(V p,int k");j=s.index(" *o=id;return d*sc;}",i);t=s[i:j]
    a="  if(k==12){f ha";assert a in t
    return s[:i]+t.replace(a,BODY.lstrip('\n')+a,1)+s[j:]
THING=r'''
 case 170:{V c=sub(p,v(0,0,-.9f));f k2=(fabsf(c.x)*1.55f+c.y-2.1f)/1.84f+.02f*sinf(c.z*7);f a=fmaxf(fmaxf(k2,fabsf(c.z)-1.1f),-c.y);U(a,APRON);f o2=fmaxf(fmaxf(fabsf(p.x)*2.6f+p.y-1.45f,-p.y)*.36f,fabsf(p.z-.20f)-.04f);U(o2,HOLE);for(int s=-1;s<=1;s+=2){U(cap(p,v(s*1.34f,0,.24f),v(-s*.12f,2.24f,.24f),.045f,.04f),WOOD);U(cap(p,v(s*1.30f,.12f,.2f),v(s*1.75f,0,.7f),.02f,.02f),DARK);}
  for(int i=0;i<4;i++){f q=fabsf(c.z+.75f-.5f*i)-.02f;U(fmaxf(k2-.012f,q),DARK);}break;}
 case 171:case 172:{U(cap(p,v(0,0,0),v(0,4.6f,0),.065f,.05f),WOOD);U(len(sub(p,v(0,4.68f,0)))-.10f,METAL);U(cap(p,v(-.05f,4.2f,.0f),v(1.75f,4.2f,.0f),.035f,.035f),WOOD);{f wv=.06f*sinf(p.x*4+p.y*2);f w=k==172?.42f:.82f;V c=sub(p,v(.10f+w,3.2f,.06f+wv));f e=box(c,v(w,.95f+.05f*sinf(p.x*9),.02f),0);if(k==172)e=fmaxf(e,(c.x+.12f*sinf(c.y*9)+.25f*c.y-.18f)*.8f);
   f u=p.x-.92f,q=p.y-3.25f,rr=hypotf(u,q),a=atan2f(q,u);int dk=(rr<.40f+.10f*cosf(4*a+.5f)&&rr>.10f&&fabsf(sinf(2*a+.25f))*rr>.045f)||(fabsf(u)<.045f&&q<-.40f&&q>-.80f);if(fabsf(fabsf(c.x)-w+.09f)<.03f||fabsf(fabsf(c.y)-.84f)<.03f)dk=1;U(e*.8f,dk?HOLE:SNOW);}U(ell(p,v(.50f,.22f,.40f))*.7f,SNOW);break;}
 case 173:{for(int s=-1;s<=1;s+=2)for(int q=-1;q<=1;q+=2)U(cap(p,v(s*.85f,0,-.7f+q*.7f),v(s*.55f,3.6f,-.7f+q*.45f),.085f,.07f),WOOD);for(int s=-1;s<=1;s+=2)for(int j=0;j<2;j++){U(cap(p,v(-s*.80f,.5f+1.5f*j,-.02f),v(s*.66f,1.8f+1.5f*j,-.10f),.05f,.05f),WOOD);}U(box(sub(p,v(0,3.65f,-.7f)),v(.95f,.07f,.80f),.01f),WOOD);for(int i=0;i<5;i++)U(cap(p,v(-.85f+.425f*i,3.7f,.05f),v(-.85f+.425f*i,4.2f,.05f),.035f,.035f),WOOD);U(cap(p,v(-.9f,4.2f,.05f),v(.9f,4.2f,.05f),.045f,.045f),WOOD);for(int s=-1;s<=1;s+=2)U(cap(p,v(s*.85f,3.7f,-.7f),v(s*.85f,5.3f,-.7f),.05f,.05f),WOOD);
  {V c=sub(p,v(0,5.3f,-.7f));f a=(fabsf(c.x)*.9f+c.y-.75f)*.74f;U(fmaxf(fmaxf(a,fabsf(c.z)-.95f),-c.y),SNOW);U(box(sub(c,v(0,.0f,.0f)),v(1.0f,.06f,.95f),0),WOOD);}U(box(sub(p,v(0,4.45f,-.4f)),v(.22f,.28f,.2f),.03f),LIT);for(int s=-1;s<=1;s+=2)U(cap(p,v(s*.22f,4.1f,-.18f),v(s*.22f,4.8f,-.18f),.03f,.03f),HOLE);
  for(int s=-1;s<=1;s+=2)U(cap(p,v(.25f+s*.18f,0,.42f),v(.25f+s*.18f,3.7f,.18f),.04f,.04f),WOOD);for(int i=0;i<8;i++)U(cap(p,v(.07f,.35f+.42f*i,.40f-.027f*i),v(.43f,.35f+.42f*i,.40f-.027f*i),.032f,.032f),WOOD);break;}
 case 174:{for(int s=-1;s<=1;s+=2){U(cap(p,v(-1.1f,.08f,s*.42f),v(.95f,.08f,s*.42f),.055f,.055f),WOOD);U(cap(p,v(.95f,.08f,s*.42f),v(1.30f,.55f,s*.42f),.055f,.045f),WOOD);for(int i=0;i<3;i++)U(cap(p,v(-.8f+.75f*i,.08f,s*.42f),v(-.8f+.75f*i,.40f,s*.40f),.045f,.045f),WOOD);}U(box(sub(p,v(-.05f,.42f,0)),v(1.05f,.05f,.48f),.01f),WOOD);U(box(sub(p,v(-.55f,.72f,-.05f)),v(.36f,.26f,.34f),.02f),WOOD);U(ell(sub(p,v(.25f,.68f,0)),v(.38f,.26f,.32f)),SNOW);U(cap(p,v(-.1f,.86f,.1f),v(.62f,.72f,.1f),.03f,.03f),DARK);U(cap(p,v(1.3f,.5f,.42f),v(1.75f,.1f,.1f),.02f,.02f),DARK);break;}
 case 175:{U(cap(p,v(0,0,0),v(.05f,1.0f,0),.045f,.04f),WOOD);V q=mul(sub(p,v(.05f,1.18f,0)),1/.36f);q=rz(q,.18f);f hd=helm(q,&m)*.36f;U(hd,m==HOLE?HOLE:METAL);U(ell(p,v(.42f,.18f,.34f))*.7f,SNOW);U(ell(sub(p,v(.0f,1.52f,-.02f)),v(.22f,.10f,.22f)),SNOW);break;}
 case 176:{U(len(sub(p,v(0,.42f,0)))-.55f,SNOW);U(len(sub(p,v(0,1.18f,0)))-.40f,SNOW);U(len(sub(p,v(0,1.72f,0)))-.27f,SNOW);{V q=sub(p,v(0,1.80f,0));U(fmaxf(fmaxf(hypotf(q.x,q.z)-.30f,fabsf(q.y-.10f)-.20f),-9),METAL);U(cylY(sub(q,v(0,-.09f,0)),.36f,.03f),METAL);}for(int s=-1;s<=1;s+=2){U(len(sub(p,v(s*.10f,1.68f,.25f)))-.05f,HOLE);U(cap(p,v(s*.32f,1.25f,.05f),v(s*.95f,s>0?1.55f:.95f,.15f),.035f,.022f),WOOD);}U(cap(p,v(.92f,.1f,.2f),v(.98f,2.1f,.12f),.03f,.022f),WOOD);for(int i=0;i<3;i++)U(len(sub(p,v(0,1.36f-.2f*i,.385f)))-.05f,HOLE);U(cap(p,v(0,1.62f,.26f),v(.02f,1.60f,.42f),.035f,.012f),WOOD);break;}
 case 177:{U(cap(p,v(0,0,0),v(0,2.3f,0),.13f,.11f),WOOD);U(ell(sub(p,v(0,2.36f,0)),v(.19f,.10f,.19f)),SNOW);for(int i=0;i<5;i++){V c=sub(p,v(0,.75f+.13f*i,0));c=rz(c,.15f);U(hypotf(hypotf(c.x,c.z)-.16f,c.y)-.045f,i&1?SNOW:BEARD);}U(cap(p,v(.14f,1.2f,.1f),v(.26f,.5f,.18f),.03f,.03f),SNOW);U(len(sub(p,v(.22f,.8f,.16f)))-.07f,SNOW);U(len(sub(p,v(.26f,.5f,.18f)))-.075f,SNOW);U(ell(p,v(.50f,.18f,.40f))*.7f,SNOW);break;}
 case 178:{V c=sub(p,v(0,.30f,0));c=rz(c,.32f);c=rx(c,.25f);U(fmaxf(cylY(c,.46f,.30f),-cylY(sub(c,v(.05f,.3f,0)),.22f,.25f)),SKIN);for(int s=-1;s<=1;s+=2)U(fmaxf(cylY(sub(c,v(0,s*.29f,0)),.49f,.045f),-cylY(sub(c,v(0,.3f,0)),.36f,.25f)),DARK);f a=atan2f(c.x,c.z)*4/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.478f,.28f),fabsf(fabsf(a)-.25f-c.y*.6f)*.35f-.022f),DARK);U(cylY(sub(c,v(0,.18f,0)),.36f,.02f),HOLE);U(ell(sub(p,v(-.35f,0,.25f)),v(.55f,.16f,.35f))*.7f,SNOW);break;}
 case 179:{for(int i=0;i<3;i++){f a=i*2.1f+.3f;U(cap(p,v(.6f*sinf(a),0,.5f*cosf(a)),v(0,1.7f,0),.045f,.035f),WOOD);}U(cap(p,v(0,1.65f,0),v(0,1.05f,0),.02f,.02f),DARK);{V c=sub(p,v(0,.82f,0));U(fmaxf(ell(c,v(.36f,.32f,.36f)),c.y-.14f),METAL);U(cylY(sub(c,v(0,.14f,0)),.38f,.035f),METAL);}break;}
 }
 *o=id;return d;}
static f sprite3'''
PORT=r'''
 if(k==17){U(ell(sub(h,v(0,.40f,-.06f)),v(.70f,.46f,.68f))-.03f*sinf(h.x*17)*sinf(h.z*17+h.y*12),DARK);U(box(rx(sub(h,v(0,.40f,.60f)),.12f),v(.36f,.17f,.05f),.06f)-.015f*sinf(h.x*22),HOLE);for(int s2=-1;s2<=1;s2+=2)U(ell(sub(h,v(s2*.60f,-.12f,-.02f)),v(.17f,.44f,.28f))-.02f*sinf(h.y*20+h.z*14),DARK);U(fmaxf(hypotf(h.x,h.y-.41f)-.11f,fabsf(h.z-.69f)-.04f),METAL);
  U(cap(h,v(-.52f,-.20f,.38f),v(.40f,.24f,.56f),.045f,.045f),DARK);U(ell(sub(h,v(-.20f,-.02f,.56f)),v(.15f,.13f,.07f)),DARK);for(int s2=-1;s2<=1;s2+=2){U(cap(h,v(s2*.03f,-.25f,.63f),v(s2*.27f,-.36f,.50f),.085f,.07f)-.012f*sinf(h.x*34),BEARD);U(cap(h,v(s2*.27f,-.36f,.50f),v(s2*.36f,-.74f,.40f),.07f,.025f)-.010f*sinf(h.x*34),BEARD);}
  {f y=p.y+.98f;f q=(hypotf(p.x*.86f,p.z)-mix(1.05f,.44f,ss(-.70f,.14f,y))-.02f*sinf(atan2f(p.x,p.z)*9))*.6f;q=fmaxf(q,fmaxf(y-.05f,-y-1.4f));U(q,CLOTH);U(ell(sub(p,v(0,-1.0f,.02f)),v(.70f,.20f,.62f))-.05f*sinf(p.x*15)*sinf(p.z*15+p.y*11),BEARD);U(cap(p,v(.16f,-1.05f,.62f),v(.02f,-2.2f,.80f),.075f,.075f),SNOW);}
  {V q=sub(p,v(1.18f,0,.10f));U(cap(q,v(-.06f,-2.4f,0),v(.02f,1.6f,0),.055f,.05f),WOOD);}}
 if(k==5){f ca=ell(sub(h,v(-.03f'''
s=body(open('../v5/s5.c').read())
def r(a,b):
    global s
    assert a in s,a[:80];s=s.replace(a,b,1)
r(" }\n *o=id;return d;}\nstatic f sprite3",THING.lstrip('\n'))
r(" if(k==5){f ca=ell(sub(h,v(-.03f",PORT.lstrip('\n'))
r("k0==9||k0==11||k0==13?4","k0==9||k0==11||k0==13||k0==17?4")
open('s6.c','w').write(s)

s=body(open('../v5/m5.c').read())
SC=r'''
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
 {V k=sub(p,v(-1.95f,.03f,-2.0f));f h=who(k,20,1.6f,.5f,0,&m);U(h,m);}{V k=sub(p,v(2.05f,.03f,-2.2f));f h=who(k,1,1.5f,-.5f,0,&m);U(h,m);}*o=id;return d;}
static f m_stup(V p,int*o){f d=1e9;int id=0,m;{f rr=hypotf(p.x,p.z);f b=fmaxf(ell(sub(p,v(0,.25f,0)),v(1.18f,1.05f,1.18f)),p.y-.55f);b=fmaxf(b,-ell(sub(p,v(0,.62f,0)),v(.98f,.72f,.98f)));U(b*.8f,STONE);U(fmaxf(fabsf(rr-1.09f)-.11f,fabsf(p.y-.55f)-.07f),STONE);U(cylY(sub(p,v(0,-.85f,0)),.75f,.12f),STONE);}
 for(int i=0;i<7;i++){f a=i*2.4f,r=.22f+.09f*i;V c=sub(p,v(r*cosf(a)*.8f,.12f+.035f*i,r*sinf(a)*.8f));c=ry(c,a+.12f*sinf(T));c=rx(c,.4f);U(ell(c,v(.24f,.05f,.17f))*.5f,RED);}
 {f a=.10f*sinf(T);V q=sub(p,v(.25f+.15f*cosf(T),.18f,.1f*sinf(T)));q=rz(q,-.42f+a*.3f);U(cap(q,v(0,.05f,0),v(0,1.9f,0),.17f,.11f),WOOD);U(ell(sub(q,v(0,.05f,0)),v(.21f,.20f,.21f)),WOOD);V c=sub(q,v(0,1.35f,0));for(int i=0;i<4;i++)U(hypotf(hypotf(c.x,c.z)-.16f,c.y-.19f+.125f*i)-.075f,SKIN);U(cap(c,v(.15f,.0f,-.1f),v(1.5f,.35f,-1.0f),.20f,.36f),CLOTH);}
 {V c=sub(p,v(-1.15f,.25f,.35f));for(int i=0;i<4;i++)U(cap(c,v(-.02f,.10f-.13f*i,.10f),v(.12f+.02f*i,.12f-.14f*i,.36f-.03f*i),.075f,.065f),SKIN);U(cap(c,v(-.05f,-.08f,.05f),v(-1.3f,.0f,-.7f),.22f,.36f),CLOTH);}(void)m;*o=id;return d;}
static f m_rost(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-.85f,.20f,2.2f));c=rz(c,-.20f);c=rx(c,.42f);f h=sbar(mul(c,1/.66f),1,&m)*.66f;U(h,m);V q=sub(p,v(-.82f,1.42f,2.22f));q=rz(q,.06f*sinf(T));f k=flow(mul(q,1/.86f),1.1f,RED,&m)*.86f;U(k,m);}
 {V c=sub(p,v(.35f,.06f,-4.6f));f h=who(c,0,1.7f,3.14159f,.03f*fabsf(sinf(T)),&m);U(h,m);}{V c=sub(p,v(1.60f,.06f,-4.3f));f h=who(c,1,1.6f,3.3f,.03f*fabsf(sinf(T+1)),&m);U(h,m);}{V c=sub(p,v(2.95f,.06f,-4.8f));f h=who(c,10,1.6f,3.0f,.02f*fabsf(sinf(T+2)),&m);U(h,m);}
 for(int s=0;s<3;s++)for(int i=0;i<6;i++){V c=sub(p,v(-.25f+.75f*s+(.10f+.10f*s)*i+(i&1?.09f:-.09f),.08f,2.0f-.85f*i));U(ell(c,v(.07f,.05f,.13f)),SIL);}*o=id;return d;}
static f m_shagi(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V k=sub(p,v(-.75f,.05f,1.3f));k=ry(k,.15f);f h=body(mul(k,1/1.95f),0,T,1,&m)*1.95f;U(h,m);}{V c=sub(p,v(1.35f,.06f,-3.6f));f h=who(c,10,1.7f,-.2f,0,&m);U(h,m);}
 for(int i=0;i<7;i++){V c=sub(p,v(1.15f-.26f*i+(i&1?.10f:-.10f),.08f,-2.9f+.62f*i));U(ell(c,v(.075f,.05f,.13f)),SIL);}*o=id;return d;}
'''
a=s.index("static f map(V p){switch(S)");s=s[:a]+SC+s[a:]
N=['lager','flagi','snegov','uhod','cvet','troe','mirk','dar','stup','rost','shagi']
r("static f map(V p){switch(S){","static f map(V p){switch(S){"+''.join(f"case {40+i}:return m_{n}(p,&ID);" for i,n in enumerate(N)))
L='LL(-.45f,.60f,.70f,1,.4f,-.3f)'
r(" switch(S){\n case 30:",f''' switch(S){{
 case 40:CM(.15f,1.75f,8.4f,.10f,1.90f,-2,.37f){L}z.far=26;break;
 case 41:CM(.0f,1.35f,8.0f,.0f,1.65f,-2,.37f){L}z.far=24;break;
 case 42:CM(.05f,1.55f,7.2f,.05f,1.20f,0,.29f){L}z.far=16;break;
 case 43:CM(.25f,1.85f,7.6f,.15f,1.20f,-1,.31f){L}z.far=20;break;
 case 44:CM(.10f,1.75f,6.6f,.0f,1.22f,0,.275f){L}z.far=14;break;
 case 45:CM(.0f,1.75f,7.8f,.0f,1.28f,0,.325f){L}z.far=16;break;
 case 46:CM(.0f,1.55f,7.2f,.0f,1.22f,0,.285f){L}z.far=16;break;
 case 47:CM(.0f,1.75f,7.8f,.05f,1.62f,0,.295f){L}z.far=16;break;
 case 48:CM(.0f,3.9f,5.2f,.05f,.28f,0,.315f)LL(-.50f,.80f,.40f,1,.35f,-.4f)z.mx=4;z.k=22;break;
 case 49:CM(.25f,1.65f,7.6f,.30f,1.35f,-1,.32f){L}z.far=20;break;
 case 50:CM(.0f,1.45f,7.8f,.10f,1.45f,-1,.32f){L}z.far=20;break;
 case 30:''')
SN="(S==34||S==35||S>=40&&S!=48)"
n=s.count("S==34||S==35");s=s.replace("S==34||S==35",SN)
for a,b in(("(S>=20&&S<30||S==34)&&S!=21&&S!=24)vl=df>.42f","(S>=20&&S<30||S==34||S>=40&&S!=48)&&S!=21&&S!=24)vl=df>.42f"),("if(S>=20&&S<30||S==34)vl=.03f;break;","if(S>=20&&S<30||S==34||S>=40&&S!=48)vl=.03f;break;")):r(a,b)
r("if((S==25||S==30||S==34)&&id==FIG)vl=.0f;","if((S==25||S==30||S>=34)&&id==FIG)vl=.0f;if(S>=40&&S!=48){if(id==APRON)vl=df>.12f||n.y>.3f?1.1f:.45f;if(id==STEM)vl=0;if(id==SKIN)vl=df>.10f?1.05f:.35f;if(id==HAIR)vl=.03f;if(id==PAT)vl=pat(gk,gu,gv)>.5f?1.0f:.0f;if(id==WOOD)vl=df>.5f?.45f:.05f;if(id==BEARD)vl=df>.2f?1.0f:.35f;}")
r("(S==34?46:16)","(S==41||S==43||S==50?60:S==34?46:16)")
open('m6.c','w').write(s)
