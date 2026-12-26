s=open('mkm.py').read();i=s.index("new=r'''")+8;j=s.index("'''",i+1)
# берём готовый рендер, меняем сцены
new=s[i:j];lib=open('s3.c').read();lib=lib[:lib.index('static int PORT=0;')]
a=new.index("static f map(V p){switch(S)");b=new.index("static V grad(V p)")
head=new[:new.index("static f m_ext(V p")]
sc=r'''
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
'''
mp="static f map(V p){switch(S){case 10:return m_abbey(p,&ID);case 11:return m_bell(p,&ID);case 12:return m_vats(p,&ID);case 13:return m_girl(p,&ID);case 14:return m_lesson(p,&ID);case 15:return m_dno(p,&ID);case 16:return m_izba(p,&ID);default:return m_hands(p,&ID);}}\n"
rest=new[b:]
def r(a,b):
    global rest
    assert rest.count(a)>=1,a[:70];rest=rest.replace(a,b,1)
r(" switch(S){\n",r''' switch(S){
 case 10:CM(-.3f,1.5f,8.6f,.10f,1.95f,-2,.36f)LL(-.45f,.50f,.80f,1,.4f,-.3f)z.mx=12;z.k=40;z.far=30;break;
 case 11:CM(-.6f,.35f,8.6f,.05f,.75f,0,.36f)LL(-.62f,.55f,.60f,1,.4f,-.4f)z.mx=6;z.k=30;break;
 case 12:CM(.10f,1.75f,5.4f,.0f,1.25f,-4,.50f)LL(-.5f,.7f,.5f,1,.3f,-.5f)z.pt=1;z.lp=v(-.6f,3.6f,3.2f);z.mx=9;z.k=20;break;
 case 13:CM(.0f,2.0f,7.4f,.08f,1.70f,0,.325f)LL(-.35f,.6f,.75f,1,.3f,-.4f)z.mx=6;z.k=26;break;
 case 14:CM(.0f,1.75f,7.6f,.0f,1.55f,0,.315f)LL(-.3f,.6f,.7f,1,.4f,-.4f)z.pt=1;z.lp=v(0,2.3f,2.6f);z.mx=4;z.k=16;break;
 case 15:CM(.0f,8.8f,.9f,.0f,0,.0f,.315f)LL(-.45f,.85f,.30f,1,.6f,-.4f)z.mx=4;z.k=20;break;
 case 16:CM(.0f,1.95f,6.9f,.0f,1.05f,0,.345f)z.pt=1;z.lp=v(.05f,1.35f,1.0f);z.L2=nrm(v(1,.5f,-.4f));z.mx=4;z.k=16;break;
 case 17:CM(.0f,6.6f,6.6f,.0f,.45f,.05f,.33f)LL(-.55f,.75f,.45f,1,.4f,-.4f)z.mx=4;z.k=24;break;
''')
r("if(S==0)vl=mix(1.2f,.35f,ss(.35f,1.05f,yy+.6f*(fbm(xx*1.5f+3,yy*5)-.5f)));","if(S==0)vl=mix(1.2f,.35f,ss(.35f,1.05f,yy+.6f*(fbm(xx*1.5f+3,yy*5)-.5f)));else if(S==10){vl=.03f;f r=hypotf(xx+.52f,yy-.66f);vl=r<.15f?1.2f:.03f+.25f*ss(.6f,.15f,r);if(h2(X*3,Y*5)>.994f&&yy>.0f)vl=1.2f;}else if(S==11)vl=mix(.0f,.55f,ss(.9f,-.6f,yy));")
r("if(S==1){f r2=len(sub(z.lp,p));","if(S==16||S==14||S==12){f r2=len(sub(z.lp,p));lit*=S==12?cl(30/(r2*r2),.35f,1.6f):cl((S==16?4.2f:7.5f)/(r2*r2),0,1.7f);}if(S==1){f r2=len(sub(z.lp,p));")
r("if(S==5)vl=lit*.30f","if(S==17||S==13||S==14||S==16){f x=p.x*1.6f+.5f*((int)floorf(p.z*1.6f+50)&1),y=p.z*1.6f;x-=floorf(x);y-=floorf(y);vl=(x<.05f||y<.07f)?0:(.04f+lit*(S==17?.20f:.75f))*mix(.5f,1,a);}else if(S==5)vl=lit*.30f")
r("case STONE:vl=","case STONE:if(S==12||S==14||S==10){f y=p.y*(S==10?2.6f:2.2f),u=(S==10?p.x*1.6f+p.z:S==14&&fabsf(n.z)>.7f?p.x*1.2f:p.z*1.2f)+.5f*((int)floorf(y+20)&1);int by=(int)floorf(y+20),bu=(int)floorf(u+50);y-=floorf(y);u-=floorf(u);vl=((y<.09f||u<.05f)?.03f:(.05f+lit*1.1f)*(.6f+.5f*h2(bu,by)))*mix(.4f,1,a);break;}vl=")
r("if(S==5&&id!=LIT","if(S==15&&id==FLOUR)vl=1.1f;if(S==15&&id==WOOD)vl*=1.5f;if(S==5&&id!=LIT")
r("t=S==7?4.2f:.5f","t=S==7?4.2f:S==12?.2f:.5f")
r("case WALL:{f y=S==0?p.y*3.6f:S==7?p.x*1.5f:","case WALL:{if(S==13||S==16)lit*=.42f;f y=S==0?p.y*3.6f:S==7||S>=10?p.x*1.5f:")
open('m3.c','w').write((lib+head+sc+mp+rest).replace('enum{ROOF=20','enum{ROOF=36').replace('cnt[40]','cnt[60]').replace('i<40;i++)if(cnt','i<60;i++)if(cnt'))
