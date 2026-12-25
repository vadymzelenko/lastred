s=open('../k_d.c').read()
i=s.index('static V grad(V p)');lib=s[:s.rindex('static f map(V p)',0,i)]
j=s.index('static f facep(');mid=s[i:j]
new=r'''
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
'''
main=r'''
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
'''
open('s.c','w').write(lib+new+mid+main)
