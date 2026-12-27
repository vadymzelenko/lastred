import re
BODY=r'''
  if(k==12){f ha=ell(sub(h,v(0,.08f,-.05f)),v(.335f,.33f,.33f));ha=fmaxf(ha,-ell(sub(h,v(0,-.10f,.26f)),v(.25f,.26f,.32f)));U(ha*.8f,HAIR);
   U(cylY(sub(h,v(0,.36f,-.02f)),.27f,.20f)-.01f,DARK);U(fmaxf(fabsf(hypotf(h.x,h.z+.02f)-.285f)-.022f,fabsf(h.y-.22f)-.045f),SNOW);U(box(sub(h,v(0,.17f,.27f)),v(.20f,.02f,.11f),.02f),DARK);U(ell(sub(h,v(0,.66f,.16f)),v(.075f,.19f,.075f)),SNOW);
   for(int s=-1;s<=1;s+=2)U(cap(b,v(s*.22f,.92f,.20f),v(-s*.16f,.50f,.30f),.040f,.040f),SNOW);
   {V c=sub(b,v(.04f,.40f,.46f));c=rx(c,.50f);U(cylY(c,.27f,.15f),SKIN);for(int s=-1;s<=1;s+=2)U(cylY(sub(c,v(0,s*.15f,0)),.288f,.022f),DARK);U(cylY(sub(c,v(0,.165f,0)),.245f,.02f),SNOW);f a=atan2f(c.x,c.z)*4/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.278f,.14f),fabsf(fabsf(a)-.25f-c.y*.9f)*.2f-.012f),DARK);}}
  if(k==13){f ha=ell(sub(h,v(0,.10f,-.05f)),v(.345f,.33f,.34f))-.03f*sinf(h.x*17+h.z*9);ha=fmaxf(ha,-ell(sub(h,v(0,-.08f,.26f)),v(.25f,.27f,.32f)));U(ha*.75f,HAIR);f be=(hypotf(h.x,(h.z-.08f)*1.05f)-.245f)*.7f;be=fmaxf(be,fmaxf(h.y+.15f,-h.y-.33f));be=fmaxf(be,-h.z-.02f);U(be,HAIR);
   U(fmaxf(hypotf(hypotf(b.x,b.z*1.05f)-.23f,(b.y-.97f)*.9f)-.085f,-9),SNOW);U(cap(b,v(.12f,.95f,.24f),v(.16f,.55f,.34f),.07f,.06f),SNOW);U(cap(b,v(-.28f,.95f,.12f),v(.30f,.42f,.26f),.035f,.035f),DARK);U(box(sub(b,v(.40f,.40f,.05f)),v(.13f,.15f,.16f),.05f),WOOD);}
  if(k==14){U(ell(sub(h,v(0,.20f,-.02f)),v(.41f,.24f,.40f))-.02f*sinf(h.x*26)*sinf(h.z*26+h.y*20),HAIR);U(ell(sub(h,v(0,.36f,-.02f)),v(.30f,.20f,.30f)),SNOW);f be=(hypotf(h.x,(h.z-.12f)*1.1f)-mix(.14f,.31f,ss(-.75f,-.10f,h.y))-.025f*sinf(h.x*30))*.65f;be=fmaxf(be,fmaxf(h.y+.09f,-h.y-.78f));be=fmaxf(be,-h.z-.02f);U(be,BEARD);U(ell(sub(h,v(0,-.05f,.32f)),v(.075f,.075f,.08f)),SKIN);
   {V c=sub(b,v(-.52f,.55f,.14f));c=rz(c,.10f);U(cap(c,v(0,-.45f,0),v(0,.60f,0),.035f,.035f),WOOD);U(box(sub(c,v(-.10f,.56f,0)),v(.15f,.11f,.035f),.02f),METAL);}}
'''
def body(s):
    def r(a,b):
        nonlocal s
        assert a in s,a[:70];s=s.replace(a,b,1)
    r("k==9?.66f:1;p=mul","k==9||k==12?.66f:k==14?1.12f:1;p=mul")
    r("  if(k==7){U(ell(sub(h,v(0,.17f,-.03f))",BODY.lstrip('\n')+"  if(k==7){U(ell(sub(h,v(0,.17f,-.03f))")
    return s
BIRCH=r'''
static f birch(V c,f H,f R,int sd,int*o){f d=1e9;int id=0;f ln=(h2(sd,1)-.5f)*.35f;f t=cap(c,v(0,-.2f,0),v(ln,H,0),R,R*.45f);
 for(int i=0;i<5;i++){f y=H*(.42f+.12f*i),s=i&1?1:-1,L=(.55f+.5f*h2(sd,i+3))*(1.25f-.16f*i)*H*.23f;V a=v(ln*y/H,y,0),b=v(ln*y/H+s*L,y+L*.95f,.25f*(h2(sd,i+9)-.5f));t=smin(t,cap(c,a,b,R*.34f,R*.10f),.04f);V e=v(mix(a.x,b.x,.55f),mix(a.y,b.y,.55f),0);t=fminf(t,cap(c,e,v(e.x+s*.02f,e.y+L*.72f,.0f),R*.16f,R*.05f));}
 if(t<d){d=t;id=BIRCHM;}*o=id;return d;}
static f bmark(V p){f y=p.y*4.6f,a=atan2f(p.x,p.z)*1.6f;int j=(int)floorf(y);f fy=y-j,u=a*1.0f+h2(j,7)*3.f;int i=(int)floorf(u);f fu=u-i;if(h2(i+20,j+3)>.52f&&fy>.30f&&fy<.62f&&fu<.62f)return 0;if(p.y<.22f&&h2((int)floorf(a*4),(int)floorf(p.y*14))>.55f)return 0;return 1;}
static f firs(V c,f H,int*o){f d=1e9;int id=0;U(cap(c,v(0,-.1f,0),v(0,H*.4f,0),.12f,.09f),DARK);f a=atan2f(c.x,c.z);for(int i=0;i<4;i++){f y0=H*(.16f+.19f*i),r0=H*(.34f-.065f*i),h1=H*.34f;f q=(c.y-y0)/h1;f k=(hypotf(c.x,c.z)-r0*(1-q)*(1+.10f*cosf(a*7+i*2)))*.62f;k=fmaxf(k,fmaxf(c.y-y0-h1,y0-c.y-.03f*cosf(a*7+i*2)));U(k,SNOW);f sh=(hypotf(c.x,c.z)-r0*.94f)*.7f;U(fmaxf(sh,fabsf(c.y-y0+.035f)-.03f),LEAF);}*o=id;return d;}
'''
SB=BIRCH.replace('if(t<d){d=t;id=BIRCHM;}*o=id;return d;}','if(t<d){d=t;id=BIRCHM;}for(int i=0;i<5;i++){f y=H*(.50f+.11f*i),s=i&1?1:-1,L=(.75f+.4f*h2(sd,i+3))*(1.3f-.17f*i)*H*.30f;V a=v(ln*y/H,y,0),b=v(ln*y/H+s*L,y+L*.95f,.1f);U(cap(c,a,b,.062f,.030f),DARK);V e=v(mix(a.x,b.x,.5f),mix(a.y,b.y,.5f),0);U(cap(c,e,v(e.x-s*.02f,e.y+L*.75f,.0f),.045f,.025f),DARK);}U(cap(c,v(ln*.95f,H*.95f,0),v(ln*1.1f,H*1.2f,0),.06f,.02f),DARK);*o=id;return d;}').replace('f y=p.y*4.6f,a=atan2f(p.x,p.z)*1.6f;','f y=p.y*2.7f,a=atan2f(p.x,p.z)*1.3f;').replace('fy>.30f&&fy<.62f&&fu<.62f','fy>.30f&&fy<.66f&&fu<.72f').replace('>.52f&&fy','>.40f&&fy')
s=body(open('../v/s3.c').read())
def r(a,b):
    global s
    assert a in s,a[:70];s=s.replace(a,b,1)
i=s.index('SKYL')
m=re.search(r'enum\{[^}]*FLAME[^}]*\};',s);assert m
s=s.replace(m.group(0),m.group(0)+'\nenum{BIRCHM=39};',1)
r("static f thing(V p,int k,int*o){",SB+"static f thing(V p,int k,int*o){")
r(" }\n *o=id;return d;}\nstatic f sprite3",r''' case 120:case 121:case 122:{f a=birch(p,k==120?3.3f:k==121?2.6f:2.9f,k==121?.15f:.20f,k,&m);U(a*.85f,m);break;}
 case 123:{f a=firs(p,2.5f,&m);U(a,m);break;}
 case 124:{f a=birch(p,3.2f,.25f,k,&m);for(int i=0;i<5;i++){V c=sub(p,v(-.12f+.06f*i,.55f+.22f*i,.26f));c=rz(c,.5f);U(box(c,v(.17f,.04f,.10f),0),HOLE);}U(a*.85f,m);break;}
 case 125:{f t=cap(p,v(0,-.2f,0),v(.10f,2.3f,0),.78f,.56f);f an=atan2f(p.x,p.z);t-=.045f*sinf(an*9+p.y*1.2f);t=smin(t,cap(p,v(.1f,2.0f,0),v(-1.35f,3.3f,.1f),.30f,.09f),.2f);t=smin(t,cap(p,v(.1f,2.1f,0),v(1.30f,3.6f,-.1f),.30f,.08f),.2f);t=smin(t,cap(p,v(.1f,2.2f,0),v(.05f,4.1f,-.2f),.27f,.06f),.2f);t=fminf(t,cap(p,v(-.9f,2.9f,0),v(-.95f,4.0f,0),.09f,.03f));t=fminf(t,cap(p,v(.9f,3.1f,0),v(1.75f,3.3f,0),.09f,.03f));for(int s=0;s<4;s++){f a=s*1.571f+.6f;t=smin(t,cap(p,v(cosf(a)*.5f,.2f,sinf(a)*.5f),v(cosf(a)*1.15f,-.05f,sinf(a)*1.1f),.22f,.06f),.14f);}f ho=ell(sub(p,v(.02f,1.05f,.62f)),v(.30f,.50f,.45f));int hl=-ho>t*.7f;f q=fmaxf(t*.7f,-ho);U(q,hl?HOLE:BIRCHM);U(ell(sub(p,v(.02f,1.05f,.35f)),v(.32f,.52f,.2f)),HOLE);break;}
 case 126:{V c=ry(p,.4f);f q=box(sub(c,v(-.30f,.75f,0)),v(.24f,.95f,.26f),.09f);q=fminf(q,box(rz(sub(c,v(.34f,.60f,.02f)),-.13f),v(.24f,.80f,.24f),.09f));q-=.03f*fbm(p.x*4+p.z*3,p.y*4);U(q*.8f,STONE);U(ell(sub(p,v(-.27f,1.72f,0)),v(.26f,.09f,.27f)),SNOW);U(ell(p,v(.95f,.16f,.55f)),SNOW);break;}
 case 127:{V c=ry(p,.18f);f a=atan2f(c.y-.26f,c.z);f q=(hypotf(c.y-.26f,c.z)-.27f+.02f*sinf(a*7))*.9f;U(fmaxf(q,fabsf(c.x)-1.05f),BIRCHM);U(fmaxf(hypotf(c.y-.26f,c.z)-.20f,fabsf(c.x)-1.065f),SKIN);U(ell(sub(c,v(-.2f,.52f,0)),v(.6f,.07f,.2f)),SNOW);break;}
 case 128:case 129:{for(int i=0;i<9;i++){f a=i*.698f;U(ell(sub(p,v(.72f*sinf(a),.08f,.60f*cosf(a))),v(.17f,.14f,.15f)),STONE);}for(int i=0;i<4;i++){f a=i*1.571f+.4f;U(cap(p,v(.50f*sinf(a),.05f,.42f*cosf(a)),v(-.05f*sinf(a),k==128?.55f:.24f,-.05f*cosf(a)),.075f,.06f),DARK);}
  if(k==128)for(int i=0;i<6;i++){f a=i*1.047f+T*.25f;f hh=.55f+.55f*h2(i,(int)(T*4))+(i==0?.5f:0);V c=sub(p,v(.20f*sinf(a)*(i?1:0),.22f,.16f*cosf(a)*(i?1:0)));f w=.17f*(1-cl(c.y/hh,0,1))+.02f;c.x+=.07f*sinf(c.y*7+T*3+i);U(fmaxf((hypotf(c.x,c.z)-w)*.6f,fmaxf(c.y-hh,-c.y)),LIT);}break;}
 case 130:{U(ell(sub(p,v(-.15f,.0f,0)),v(.80f,.55f,.50f))-.03f*fbm(p.x*3,p.z*3),SNOW);U(ell(sub(p,v(.60f,-.02f,.15f)),v(.48f,.32f,.36f)),SNOW);break;}
 case 131:{V c=ry(p,.30f);c=rz(c,.10f);f w=.52f*sqrtf(fmaxf(.02f,1-c.x*c.x/2.1f));f q=fmaxf(fabsf(c.z)-w,fmaxf(c.y-.42f-.12f*c.x*c.x,-c.y));f in=fmaxf(fabsf(c.z)-w+.08f,.10f-c.y);f bx=fabsf(c.x)-1.38f;U(fmaxf(fmaxf(q,-in),bx)*.6f,WOOD);U(fmaxf(fmaxf(fmaxf(in,q),c.y-.16f),bx)*.6f,SNOW);for(int s=-1;s<=1;s+=2)U(box(sub(c,v(s*.55f,.32f,0)),v(.09f,.03f,.46f),.01f),WOOD);U(ell(p,v(1.6f,.08f,.8f)),SNOW);break;}
 case 132:{U(cylY(sub(p,v(0,.20f,0)),.34f+.02f*sinf(atan2f(p.x,p.z)*6),.24f),BIRCHM);U(cylY(sub(p,v(0,.44f,0)),.27f,.02f),SKIN);U(fmaxf(fabsf(hypotf(p.x,p.z)-.15f)-.015f,fabsf(p.y-.465f)-.01f),HOLE);break;}
 case 133:{V c=sub(p,v(0,.30f,0));c=rx(c,-.10f);U(cylY(c,.36f,.24f),SKIN);for(int s=-1;s<=1;s+=2)U(cylY(sub(c,v(0,s*.24f,0)),.40f,.045f),DARK);U(cylY(sub(c,v(0,.27f,0)),.35f,.03f),SNOW);f a=atan2f(c.x,c.z)*6/3.14159f;a-=roundf(a);U(fmaxf(cylY(c,.385f,.22f),fabsf(fabsf(a)-.25f-c.y*.75f)*.18f-.022f),DARK);break;}
 case 134:{f a=birch(p,2.4f,.17f,k,&m);U(a*.85f,m);V c=sub(p,v(.10f,1.05f,.20f));for(int s=-1;s<=1;s++)U(cap(c,v(0,0,0),v(.16f+.05f*s,-.40f+.10f*s,.06f),.05f,.035f),SNOW);U(len(c)-.085f,SNOW);break;}
 }
 *o=id;return d;}
static f sprite3''')
r("if(big&&(S<30","if(big&&S<120&&(S<30")
r("     case SKIN:vl=1.0f;" if "     case SKIN:vl=1.0f;" in s else "    switch(id){case SKIN:vl=1.0f;","    switch(id){case BIRCHM:vl=1.1f;if(!bmark(S==127?v(p.z,p.x+3,p.y-.26f):p)||n.y<-.45f)vl=0;if(S==125){f y=atan2f(p.x,p.z)*5+p.y*.7f;y-=floorf(y);if(y<.16f)vl=.0f;}break;case SKIN:vl=1.0f;")
# портреты: 7 Мирк, 8 Ян, 9 лесоруб
r("f hx=k==2?.60f:k==1?.55f","f hx=k==2||k==9?.60f:k==1||k==7?.55f");r("hy=k==1?.60f:.68f","hy=k==1||k==7?.60f:.68f")
s=s.replace("k==1?-.36f:-.42f,.13f","k==1||k==7?-.36f:-.42f,.13f",1).replace("f nl=k==2||k==4?.74f:k==1?.61f:.66f,nr=k==2?.115f:k==4?.105f:k==1?.065f:.08f","f nl=k==2||k==4||k==9?.74f:k==1||k==7?.61f:.66f,nr=k==2?.115f:k==4||k==9?.105f:k==1||k==7?.065f:.08f",1)
s=s.replace("if(k==1||k==2||k==4)U(ell(sub(h,v(s*(hx","if(k==1||k==2||k==4||k==7||k==8)U(ell(sub(h,v(s*(hx",1)
s=s.replace("k==2?.33f:k==1?.18f:.22f","k==2?.33f:k==1||k==7?.18f:.22f",1).replace("v(0,k==1?-1.72f:-1.88f,-.08f)","v(0,k==1||k==7?-1.72f:-1.88f,-.08f)",1).replace("f w=k==2?1.55f:k==1?.88f","f w=k==2||k==9?1.5f:k==1||k==7?.90f",1)
r(" if(k==5){f ca=ell(sub(h,v(-.03f",r''' if(k==7){f s=ell(sub(h,v(0,.10f,-.08f)),v(.61f,.62f,.60f))-.02f*sinf(h.x*30+h.y*4);s=fmaxf(s,h.z-.20f-.30f*ss(.18f,.42f,h.y));U(s*.7f,HAIR);{V q=sub(h,v(0,.86f,-.06f));q=rx(q,-.06f);U((cylY(q,.56f+.06f*q.y,.44f)-.02f)*.9f,DARK);U(fmaxf(fabsf(hypotf(q.x,q.z)-.575f)-.03f,fabsf(q.y+.36f)-.085f),SNOW);U(box(rx(sub(q,v(0,-.44f,.56f)),.22f),v(.42f,.035f,.22f),.03f),HOLE);{V e=sub(q,v(0,.08f,.60f));f a=atan2f(e.x,e.y),rr=hypotf(e.x,e.y);f fl=rr-.13f-.045f*cosf(a*5);U(fmaxf(fl,fabsf(e.z)-.05f)*.7f,METAL);}U(ell(sub(q,v(0,.66f,.42f)),v(.15f,.36f,.15f))-.02f*sinf(q.y*30+q.x*20),SNOW);}
  for(int s2=-1;s2<=1;s2+=2){f q=fmaxf(ell(c,v(w+.05f,1.13f,.77f)),fabsf(c.x*.80f+s2*(c.y-.30f)*.60f)-.10f);U((c.z>0?q:9)*.6f,SNOW);}for(int i=0;i<3;i++)U(len(sub(p,v(-.0f,-1.02f-.30f*i,.62f+.10f*i)))-.055f,METAL);
  {V q=sub(p,v(.10f,-2.02f,.95f));q=rx(q,.35f);U(cylY(q,.66f,.30f),SKIN);U(cylY(sub(q,v(0,.32f,0)),.70f,.06f),DARK);U(cylY(sub(q,v(0,.36f,0)),.62f,.04f),SNOW);}for(int s2=-1;s2<=1;s2+=2){f bt=.10f*fmaxf(0,sinf(T*2+(s2>0?0:3.14f)));U(cap(p,v(s2*.72f,-1.55f+bt,1.0f),v(s2*.16f+.08f,-1.58f+bt*.4f,1.15f),.035f,.032f),WOOD);U(len(sub(p,v(s2*.72f,-1.57f+bt,1.0f)))-.13f,SKIN);}}
 if(k==8){f s=ell(sub(h,v(0,.16f,-.10f)),v(.60f,.64f,.60f))-.05f*sinf(h.x*11+h.y*5)*sinf(h.z*9);s=fmaxf(s,h.z-.20f-.34f*ss(.24f,.46f,h.y+.10f*sinf(h.x*9)));U(s*.6f,HAIR);f bd=(hypotf(h.x,(h.z-.08f)*1.08f)-mix(.26f,.47f,ss(-.75f,-.25f,h.y))-.02f*sinf(h.x*34))*.55f;bd=fmaxf(bd,fmaxf(h.y+.26f-.50f*ss(.28f,.52f,fabsf(h.x)),-h.y-.76f));bd=fmaxf(bd,-h.z-.02f);bd=fmaxf(bd,-ell(sub(h,v(0,-.36f,.62f)),v(.17f,.05f,.2f)));U(bd,HAIR);U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.255f,.58f),v(.26f,-.34f,.44f),.05f,.03f),HAIR);
  {V q=sub(p,v(0,-.86f,0));q=rx(q,-.12f);f a=atan2f(q.x,q.z);f z=hypotf(hypotf(q.x,q.z*1.05f)-.46f,q.y*.85f)-.20f-.02f*sinf(a*12+q.y*9);U(z*.8f,SNOW);U(cap(p,v(.20f,-.95f,.52f),v(.30f,-2.1f,.80f),.18f,.20f)-.02f*sinf(p.y*16),SNOW);}U(fmaxf(ell(c,v(w+.05f,1.12f,.77f)),fabsf(c.x*.75f+c.y*.66f-.12f)-.07f)*.6f,DARK);}
 if(k==9){U(ell(sub(h,v(0,.36f,-.05f)),v(.72f,.32f,.70f))-.035f*sinf(h.x*17+h.y*6)*sinf(h.z*17+h.y*9),HAIR);U(ell(sub(h,v(0,.66f,-.05f)),v(.56f,.42f,.54f)),STONE);for(int s2=-1;s2<=1;s2+=2)U(ell(sub(h,v(s2*.62f,.02f,-.02f)),v(.14f,.36f,.26f))-.03f*sinf(h.y*20+h.z*9),HAIR);
  f bw=mix(.22f,.66f,ss(-1.55f,-.35f,h.y));f bd=(hypotf(h.x,(h.z-.08f)*1.1f)-bw-.045f*sinf(h.x*20+3*sinf(h.y*5)))*.5f;bd=fmaxf(bd,fmaxf(h.y+.18f-.45f*ss(.32f,.56f,fabsf(h.x)),-h.y-1.5f));bd=fmaxf(bd,-h.z-.02f);U(bd,BEARD);U(cap(v(fabsf(h.x),h.y,h.z),v(.03f,-.235f,.64f),v(.40f,-.40f,.42f),.095f,.05f)-.015f*sinf(h.x*36),BEARD);
  {V q=sub(p,v(-1.12f,-.75f,.55f));q=rz(q,-.16f);U(cap(q,v(0,-1.6f,0),v(0,1.0f,0),.065f,.065f),WOOD);f bl=box(sub(q,v(.24f,.82f,0)),v(.30f,.20f+.18f*cl(q.x,0,1),.05f),.02f);U(bl,METAL);U(len(sub(q,v(.03f,-.55f,.10f)))-.19f,SKIN);}}
 if(k==5){f ca=ell(sub(h,v(-.03f''')
s=s.replace("static f fp(int k,f x,f y,int blink){","static f fp(int k0,f x,f y,int blink){int k=k0==7?1:k0==8?0:k0==9?4:k0;",1)
i=s.index("if(ax>.24f&&ax<.40f&&fabsf(y+.16f)<.055f") ;s=s[:i]+"if(k0==1&&"+s[i+3:]
s=s.replace("if(k0==1&&ax>.24f","if(k0==1&&ax>.24f")
open('s4.c','w').write(s)

# ---------- катсцены
s=body(open('../q3/m3.c').read())
s=s.replace("static f jag(","enum{BIRCHM=58};\nstatic f jag(",1)
a=s.index("static f map(V p){switch(S)")
if 'LEAF' not in s:BIRCH=BIRCH.replace('LEAF','DARK')
SC=BIRCH+r'''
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
'''
s=s[:a]+SC+s[a:]
s=s.replace("static f map(V p){switch(S){","static f map(V p){switch(S){case 20:return m_les(p,&ID);case 21:return m_koster(p,&ID);case 22:return m_plechi(p,&ID);case 23:return m_lep(p,&ID);case 24:return m_led(p,&ID);case 25:return m_kray(p,&ID);case 26:return m_krug(p,&ID);case 27:return m_brb(p,&ID);",1)
s=s.replace(" switch(S){\n case 10:",''' switch(S){
 case 20:CM(.35f,1.55f,8.4f,.0f,1.75f,-2,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=15.5f;break;
 case 21:CM(.0f,3.0f,7.8f,.0f,1.05f,0,.315f)z.pt=1;z.lp=v(.0f,1.55f,1.45f);z.L2=nrm(v(.2f,.6f,-.6f));z.mx=4;z.k=14;break;
 case 22:CM(-.55f,1.15f,6.9f,.0f,1.62f,1,.345f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=13;break;
 case 23:CM(.0f,1.75f,6.4f,.0f,.95f,-1,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=15;break;
 case 24:CM(.0f,7.6f,.9f,.12f,0,.0f,.285f)LL(-.45f,.85f,.30f,1,.6f,-.4f)z.mx=3;break;
 case 25:CM(.35f,1.75f,7.6f,.35f,1.55f,-3,.36f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=40;break;
 case 26:CM(.0f,6.4f,7.6f,.0f,.55f,.0f,.34f)LL(-.55f,.75f,.45f,1,.4f,-.4f)z.mx=3;break;
 case 27:CM(.10f,1.25f,7.2f,.08f,1.55f,0,.31f)LL(-.45f,.60f,.70f,1,.4f,-.3f)z.far=14.5f;break;
 case 10:''',1)
# белый день без теней
s=s.replace("if(S==0)vl=mix(1.2f,.35f","if(S==20||S==22||S==23||S==27)vl=1.2f;else if(S==25)vl=1.2f;else if(S==21){vl=.0f;if(h2(X*3,Y*5)>.992f&&yy>.35f)vl=1.2f;}else if(S==0)vl=mix(1.2f,.35f",1)
s=s.replace("    switch(id){\n    case METAL:","    if(S>=20&&S!=21&&S!=24){sh=1;lit=.30f+.75f*df;}if(S==21){f r2=len(sub(z.lp,p));lit*=cl(7.5f/(r2*r2),0,1.7f);}\n    switch(id){\n    case BIRCHM:{V q=p;f mk=bmark(v(p.x*3-floorf(p.x*3*.33f)*0,p.y,p.z));{f y=p.y*3.6f;int j=(int)floorf(y);f fy=y-j,u=n.x*1.5f+h2(j,(int)floorf(p.x*.8f+20))*3;int i=(int)floorf(u);mk=!(h2(i+20,j+(int)floorf(p.x*.8f+20)*5)>.50f&&fy>.28f&&fy<.60f);}vl=S==21?(df>.45f?.9f:.0f)*mk*(p.y<2.9f?1:0):(n.x>.62f?.0f:1.15f)*mk;(void)q;break;}\n    case METAL:",1)
s=s.replace("case SNOW:vl=(lit*1.6f+.10f)*mix(.5f,1,a);","case SNOW:vl=(lit*1.6f+.10f)*mix(.5f,1,a);if(S>=20&&S!=21){vl=1.1f;break;}if(S==21){f q=hypotf(p.x*.72f,p.z-1.25f)+.12f*sinf(atan2f(p.x,p.z)*9+T)+.08f*sinf(T*2);vl=q<1.75f?1.1f:(p.y>.35f?1.0f:0);break;}",1)
s=s.replace("if(S==15&&id==FLOUR)vl=1.1f;","if((S==15||S==24)&&id==FLOUR)vl=1.1f;if(S==24&&id==METAL)vl=.45f;if(S==25&&id==FIG)vl=.0f;",1)
s=s.replace("char fn[64];sprintf","if(S==23)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++)if(idm[y][x]!=RED&&idm[y][x]==SKY){}\n if(S==20||S==22||S==23||S==25||S==26||S==27)for(int i=0;i<16;i++){int x=(int)(h2(i,3)*N+4*sinf(T+i)+N)%N,y=((int)(h2(i,4)*N)+(int)(F*(float)N/z.n))%N;if(idm[y][x]==SKY)out[y][x]=out[y][x]?0:1;}\n char fn[64];sprintf",1)
s=s.replace("if(fabsf(a-b)>th&&","if(!(S>=20&&(i1==SNOW&&i2==SKY||i1==SKY&&i2==SNOW)&&S!=25)&&fabsf(a-b)>th&&",1)
s=s.replace("case METAL:vl=env(r)*.65f+.35f*lit+rim*2.2f+powf(fmaxf(dot(r,ll),0),18)*sh;","case METAL:vl=env(r)*.65f+.35f*lit+rim*2.2f+powf(fmaxf(dot(r,ll),0),18)*sh;if(S>=20&&S!=21&&S!=24)vl=df>.42f?1.0f:.05f;",1)
s=s.replace('case MAIL:case CLOTH:vl=lit*.45f*a+rim*1.6f;break;','case MAIL:case CLOTH:vl=lit*.45f*a+rim*1.6f;if(S>=20)vl=.03f;break;',1)
open('m4.c','w').write(s)
