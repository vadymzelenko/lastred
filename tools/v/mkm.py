s=open('s2.c').read();lib=s[:s.index('static int PORT=0;')]
new=r'''
enum{SIL=30,FLOUR,LETTER,CRUST,MOON};
static int GL(int k,int x,int y){static const unsigned short F[]={0x5FDD/*М*/&0x7fff,0x2BED/*А*/,0x6BA4/*Р*/,0x7492/*Т*/,0x5DED/*И*/,0x7B6F/*О*/,0x56D5,0x7927};static const char*G[]={"101111111101101","010101111101101","110101110100100","111010010010010","101101111111101","111101101101111","101110100110101","111100110100111"};(void)F;if(x<0||y<0||x>2||y>4)return 0;return G[k&7][y*3+x]=='1';}
static f fall1(f x,f y,f k){ // сыплющаяся мука
 int i=(int)floorf(x*26);f sp=3+4*h2(i,(int)k);return h2(i,(int)floorf(y*13+T/6.28318f*24*1.0f)+(int)(k*7)*0+((int)(sp)*0))>.60f?1:0;}
static f m_ext(V p,int*o){f d=1e9;int id=0,m;f g=p.y-.55f*ss(3.4f,0,hypotf(p.x-.6f,p.z+3))*1.1f-.10f*fbm(p.x*.9f,p.z*.9f)-.02f*fbm(p.x*5,p.z*5);U(g*.7f,SNOW);
 V q=sub(p,v(1.05f,.50f,-3.2f));q=ry(q,-.30f);f a=millb(q,&m);U(a,m);a=wingd(q,T/4,&m);U(a,m);
 {V k=sub(p,v(-2.02f,-.02f,2.5f));k=ry(k,2.75f);f h=man(k,0,0,-.05f,&m);U(h,m);}
 for(int i=0;i<4;i++){static const f X[]={-3.9f,-2.9f,4.4f,2.3f},Z[]={-2.0f,-5.5f,-1.2f,1.4f};V c=sub(p,v(X[i],.02f,Z[i]));f t=cap(c,v(0,-.1f,0),v(.10f,1.35f,0),.10f,.05f);t=smin(t,cap(c,v(.10f,1.3f,0),v(-.22f,2.25f,.1f),.05f,.012f),.05f);t=smin(t,cap(c,v(.05f,.95f,0),v(.62f,1.75f,-.1f),.045f,.012f),.05f);if(i!=3)U(t,WOOD);}
 {V c=sub(p,v(.1f,.22f,1.0f));for(int i=0;i<3;i++){V e=sub(c,v(i*.55f,.12f*i-.05f,-.4f*i));e=rz(e,.3f-.35f*i);e=rx(e,.4f);f b=board(e,.34f,.20f,&m);U(b,m);}}
 *o=id;return d;}
static f m_stone(V p,int*o){f d=1e9;int id=0,m;U(p.y+.02f*fbm(p.x*4,p.z*4),GROUND);
 {f a=atan2f(p.x,p.z+.6f),r=hypotf(p.x,p.z+.6f);U((6.5f-r)*.9f,WALL);(void)a;}
 {V c=sub(p,v(.35f,0,-.7f));U(cylY(sub(c,v(0,.42f,0)),1.75f,.36f)-.02f,STONE);V t=sub(c,v(0,1.05f,0));t=ry(t,T/6);f a=atan2f(t.x,t.z)*6/6.28318f;a-=roundf(a);f r=hypotf(t.x,t.z);f k=cylY(t,1.62f,.24f);k=fmaxf(k,-(r-.24f));f gr=ss(.07f,.02f,fabsf(a)*6.28318f/6*r)*(r>.4f&&t.y>.1f)*.05f;U((k+gr)*.8f,STONE);
  U(cap(c,v(0,.8f,0),v(0,4.6f,0),.13f,.13f),WOOD);V b=ry(c,T/6);U(box(sub(b,v(0,1.62f,0)),v(1.5f,.07f,.09f),.02f),WOOD);for(int s=-1;s<=1;s+=2)U(cap(b,v(s*1.3f,1.3f,0),v(s*1.3f,1.62f,0),.05f,.05f),METAL);
  {V h=sub(c,v(.75f,2.75f,.1f));f k2=fmaxf(fmaxf(fabsf(h.x),fabsf(h.z))-mix(.16f,.62f,ss(-.5f,.45f,h.y)),fabsf(h.y)-.5f);U(k2*.6f,WALL);if(fabsf(p.y-1.75f)<.55f){f z=hypotf(h.x+.0f,h.z)-.045f-.02f*sinf(p.y*30+T*3);U(z*.7f,FLOUR);}}
  {f z=fmaxf(hypotf(c.x+1.72f,c.z-.65f)-mix(.52f,.05f,ss(0,.45f,p.y)),p.y-.5f);U(z*.6f,FLOUR);}}
 {V k=sub(p,v(-1.75f,0,.75f));k=ry(k,-.95f);k.y-=.0f;f b=body(mul(k,1/1.28f),7,0,0,&m)*1.28f;U(b,m);}
 {f k=sack(sub(p,v(2.45f,0,.9f)),1.1f,.1f);k=fminf(k,sack(sub(p,v(2.9f,0,.25f)),1.2f,-.1f));k=fminf(k,sack(sub(p,v(2.0f,0,1.5f)),.95f,-.2f));U(k,BEARD);U(fminf(tie(sub(p,v(2.45f,0,.9f)),1.1f,.1f),tie(sub(p,v(2.0f,0,1.5f)),.95f,-.2f)),DARK);}
 *o=id;return d;}
static f m_petal(V p,int*o){f d=1e9;int id=0;{f k=cylY(sub(p,v(0,-1.0f,-1.2f)),3.4f,.95f)+.02f*fbm(p.x*6,p.z*6);k+=.05f*ss(.05f,.0f,fabsf(sinf(atan2f(p.x,p.z+1.2f)*9)*.12f))*(p.y>-.12f);U(k*.8f,STONE);}
 {f k=cylY(sub(p,v(0,1.95f,-1.2f)),3.4f,1.05f)+.03f*fbm(p.x*5+9,p.y*5);U(k*.8f,STONE);}
 {f h=p.y+.06f-.13f*fbm(p.x*1.6f+4,p.z*1.6f)-.10f*expf(-(p.x*p.x+(p.z-.6f)*(p.z-.6f))*3);h=fmaxf(h,hypotf(p.x,p.z+1.2f)-3.3f);U(h*.6f,FLOUR);}
 {V c=sub(p,v(.0f,.36f+.03f*sinf(T),.75f));c=rz(c,.25f+.05f*sinf(T));c=rx(c,-.55f+.05f*sinf(T+1));c.y+=.02f;f yy=c.y+.42f;f ww=.42f*powf(cl(yy/.55f,0,1),.62f)*(1-.55f*ss(.52f,.98f,yy));f sh=fmaxf(fmaxf(fabsf(c.x)-ww,-yy),yy-.90f+.16f*expf(-c.x*c.x*160)+.55f*c.x*c.x);sh*=.75f;int vein=fabsf(c.x-.02f*sinf(yy*9))<.010f&&yy<.66f&&yy>.06f;f bend=c.z+.38f*c.x*c.x+.25f*c.y*c.y-.03f*sinf(c.x*16);U(fmaxf(sh*.8f,fabsf(bend)*.8f-.014f),vein?HOLE:RED);}
 *o=id;return d;}
static f m_bread(V p,int*o){f d=1e9;int id=0,m;U(box(sub(p,v(0,-.62f,0)),v(3.2f,.12f,1.6f),.03f),WOOD);
 {V c=sub(p,v(-.45f,.02f,-.35f));c=ry(c,-1.02f);f k=ell(c,v(1.25f,.58f,.66f));k=smin(k,ell(sub(c,v(0,-.2f,0)),v(1.2f,.35f,.7f)),.1f);k-=.035f*ss(.10f,.0f,fabsf(sinf((c.x+c.z*.5f)*4.2f)*.24f))*(c.y>.25f);f cut=c.x-.45f-.03f*fbm(c.y*8,c.z*8);k=fmaxf(k,cut);U(k*.8f,(cut>k-.02f)?LETTER:CRUST);if(id==LETTER){GU=c.z;GV=c.y;}}
 for(int i=0;i<8;i++){V c=sub(p,v(-1.0f+.42f*i,-.47f,.95f+.45f*h2(i,2)-.10f*i));c=ry(c,(h2(i,3)-.5f)*1.6f);f b=box(c,v(.16f,.03f,.26f),0);if(b<d+.0f&&b<.3f){int gx=(int)floorf((c.x+.15f)/.10f),gy=(int)floorf((c.z+.25f)/.10f);f e=GL(i,gx,gy)?b:9.f;if(e<d){d=e;id=HOLE;}}}
 {V c=sub(p,v(1.75f,-.05f,-.35f));f k=fmaxf(cylY(c,.30f,.42f),-cylY(sub(c,v(0,.2f,0)),.25f,.42f));U(k*.8f,SNOW);f h=fabsf(hypotf(c.x+.30f,c.y)-.20f)-.045f;U(fmaxf(h,fabsf(c.z)-.05f)*.8f,SNOW);}
 (void)m;*o=id;return d;}
static f m_door(V p,int*o){f d=1e9;int id=0,m;U(p.y+.02f*fbm(p.x*4,p.z*4),SNOW);
 {f k=box(sub(p,v(0,1.9f,-1.0f)),v(5,2.2f,.25f),0);U(k,HOUSE);}
 {V q=sub(p,v(.0f,1.18f,-.74f));f k=box(q,v(.80f,1.16f,.06f),.02f);if(k<d){d=k;id=PLATE;GU=q.x;GV=q.y;}f fr=box(q,v(.98f,1.32f,.12f),.02f);fr=fmaxf(fr,-box(q,v(.80f,1.18f,.5f),0));U(fr,WOOD);U(box(sub(p,v(0,.06f,-.35f)),v(1.15f,.09f,.38f),.02f),STONE);}
 {V q=sub(p,v(2.15f,1.5f,-.74f));U(box(q,v(.46f,.46f,.05f),0),LIT);f b=box(q,v(.56f,.56f,.09f),.01f);b=fmaxf(b,-fmaxf(fabsf(fabsf(q.x)-.23f)-.19f,fabsf(fabsf(q.y)-.23f)-.19f));U(b,WOOD);}
 {V k=sub(p,v(-1.22f,0,.55f));k=ry(k,.55f);k=rx(k,.03f*sinf(T));f b=body(mul(k,1/1.42f),7,0,0,&m)*1.42f;U(b,m);}
 {V k=sub(p,v(1.15f,0,.55f));k=ry(k,-.55f+.04f*sinf(T));f b=body(mul(k,1/1.36f),2,0,0,&m)*1.36f;if(b<d){d=b;id=m;if(m==PAT){GU=atan2f(k.x,k.z)*3;GV=k.y*3.6f;GK=1;}}}
 {V k=sub(p,v(-2.6f,0,.35f));U(sack(k,1.15f,.12f),BEARD);U(tie(k,1.15f,.12f),DARK);}
 *o=id;return d;}
static f m_night(V p,int*o){f d=1e9;int id=0,m;U((p.y-.08f*fbm(p.x*.9f,p.z*.9f))*.8f,GROUND);
 {f k=box(sub(p,v(.5f,1.6f,-1.4f)),v(2.7f,1.65f,.9f),.02f);k+=.06f*fabsf(sinf(p.y*5.2f))*(p.z>-.55f||p.x<-2.1f);U(k*.8f,HOUSE);V c=sub(p,v(.5f,0,-1.4f));V r=v(c.z,c.y,c.x);U(roof(r,1.35f,3.15f,3.1f,1.5f)*.8f,WOOD);U(box(sub(p,v(1.9f,4.5f,-1.6f)),v(.22f,.7f,.22f),.02f),STONE);}
 {V q=sub(p,v(.35f,1.75f,-.50f));U(box(q,v(.80f,.66f,.04f),0),LIT);f b=box(q,v(.92f,.78f,.10f),.01f);b=fmaxf(b,-fmaxf(fabsf(fabsf(q.x)-.40f)-.36f,fabsf(q.y)-.64f));U(b,WOOD);
  // силуэт старика и ведра в окне
  V h=sub(q,v(-.18f,-.02f+.02f*sinf(T),.06f));f s=hypotf(h.x*1.05f,h.y-.18f)-.19f;s=fminf(s,(hypotf(h.x-.02f,h.y+.02f)-.12f));s=fminf(s,hypotf(h.x*1.0f,fmaxf(0,-h.y-.38f)*0+(h.y+.62f)*.62f)-.34f);s=fminf(s,fmaxf(fabsf(h.x-.10f-.0f)-.05f-.10f*ss(-.35f,.05f,h.y),fabsf(h.y+.10f)-.22f));U(fmaxf(s*.8f,fabsf(q.z-.06f)-.02f),SIL);
  V k=sub(q,v(.42f,-.40f,.06f));f w=fmaxf(fabsf(k.x)-.15f-.05f*k.y,fabsf(k.y)-.15f);w=fminf(w,fmaxf(fabsf(hypotf(k.x,k.y-.15f)-.16f)-.012f,.12f-k.y));U(fmaxf(w*.8f,fabsf(q.z-.06f)-.02f),SIL);}
 {V k=sub(p,v(-1.15f,0,1.15f));k=ry(k,2.45f);f h=man(k,0,0,.02f+.01f*sinf(T),&m);U(h,m);}
 for(int i=0;i<2;i++){static const f X[]={-3.1f,3.6f},Z[]={-1.8f,-.4f};V c=sub(p,v(X[i],0,Z[i]));f t=cap(c,v(0,-.1f,0),v(.10f,1.75f,0),.12f,.06f);t=smin(t,cap(c,v(.10f,1.6f,0),v(-.32f,3.05f,.1f),.06f,.012f),.05f);t=smin(t,cap(c,v(.05f,1.25f,0),v(.82f,2.35f,-.1f),.055f,.012f),.05f);U(t,WOOD);}
 *o=id;return d;}
static f m_hand(V p,int*o){f d=1e9;int id=0,m;{f k=cylY(sub(p,v(-.2f,-1.75f,-1.6f)),4.0f,.85f)+.03f*fbm(p.x*5,p.z*5);U(k*.8f,STONE);}
 {V c=sub(p,v(-.2f,1.70f+.012f*sinf(T*3),-1.6f));c=rz(c,-.03f);f k=cylY(c,4.0f,.95f)+.03f*fbm(p.x*5+9,p.y*5);U(k*.8f,STONE);}
 {f h=p.y+.85f-.10f*fbm(p.x*2,p.z*2);h=fmaxf(h,hypotf(p.x+1.2f,p.z+1.6f)-3.9f);U(h*.6f,FLOUR);}
 {V c=sub(p,v(.02f,-.22f,1.65f));PP=.05f;c=mul(c,1/.92f);f k=glove(ry(c,.25f),&m)*.92f;if(k<d){d=k;id=m==PLATE?BEARD:m;}}
 for(int i=0;i<7;i++){f a=i*1.3f;V c=sub(p,v(1.3f*sinf(a)*(.5f+.5f*h2(i,1)),-.45f+.12f*h2(i,2),1.9f+.5f*cosf(a)));U(box(ry(c,a),v(.10f+.08f*h2(i,4),.07f,.08f),.01f),STONE);}
 *o=id;return d;}
static f m_shadow(V p,int*o){f PQ=PP;f d=1e9;int id=0,m;U((p.z+1.2f)*1.f,WALL);
 {V c=sub(p,v(.55f,-.9f,-.55f));U(box(sub(c,v(0,-.25f,0)),v(.42f,.75f,.30f),.03f),WOOD);U(box(sub(c,v(0,.48f,.0f)),v(.50f,.07f,.36f),.02f),DARK);V q=rz(sub(c,v(0,.45f,.05f)),-.35f);U(cap(q,v(0,0,0),v(0,1.25f,0),.075f,.07f),METAL);}
 {V c=sub(p,v(1.05f,.62f,-.30f));c=mul(c,1/.52f);c=rz(c,-.95f);PP=.8f;V g=ry(c,-.3f);f k=glove(g,&m)*.52f;PP=PQ;if(k<d){d=k;id=m==PLATE?METAL:m;}}
 // тот, кто проходит за спиной: виден только тенью
 {f x=mix(4.6f,-4.8f,PQ);V k=sub(p,v(x,-1.75f+.05f*fabsf(sinf(PQ*22)),3.1f));k=ry(k,-1.57f);f h=man(mul(k,1/1.42f),PQ*22,.55f,.08f,&m)*1.42f;U(h,SIL);}
 *o=id;return d;}
static f map(V p){switch(S){case 0:return m_ext(p,&ID);case 1:return m_stone(p,&ID);case 2:return m_petal(p,&ID);case 3:return m_bread(p,&ID);case 4:return m_door(p,&ID);case 5:return m_night(p,&ID);case 6:return m_hand(p,&ID);default:return m_shadow(p,&ID);}}
static V grad(V p){f e=.0035f;f a=map(add(p,v(e,-e,-e))),b=map(add(p,v(-e,-e,e))),c=map(add(p,v(-e,e,-e))),d=map(add(p,v(e,e,e)));return nrm(v(a-b-c+d,-a-b+c+d,-a+b-c+d));}
static f shadow(V p,V l,f mx,f k){f t=.03f,r=1;for(int i=0;i<90&&t<mx;i++){f d=map(add(p,mul(l,t)));if(d<.0008f)return 0;r=fminf(r,k*d/t);t+=cl(d,.012f,.3f);}return r;}
static f ao(V p,V n){f o=0;for(int i=1;i<=4;i++){f h=.06f*i;o+=(h-map(add(p,mul(n,h))))/(i+.5f);}return cl(1-o*3.2f,0,1);}
static f env(V r){f a=ss(.15f,.35f,-r.x*.75f+r.y*.35f+r.z*.35f);f b=ss(.90f,.96f,r.x*.86f+r.y*.1f-r.z*.45f);return fmaxf(a,b*.9f);}
static f poppyf(f x,f y){f u=x,w=y;f r=hypotf(u,w*1.05f),a=atan2f(w,u),R=.30f+.05f*cosf(4*a+.5f);if(r<.08f)return 1;if(fabsf(r-R)<.022f)return 1;if(r<R&&r>.13f&&fabsf(sinf(2*a+.25f))<.07f)return 1;if(w<-R*.9f&&w>-.95f&&fabsf(u-.07f*sinf(w*6))<.022f)return 1;for(int s=-1;s<=1;s+=2){f q=(u-s*.17f)*.8f+(w+.62f)*s*.6f,z=-(u-s*.17f)*s*.6f+(w+.62f)*.8f;f e=hypotf(q/.17f,z/.06f);if(fabsf(e-1)<.20f)return 1;}return 0;}
typedef struct{V a,b;f fv;V L,L2;f mx,k,far;int pt;V lp;int n;}C;
int main(int c,char**A){S=atoi(A[1]);int F0=c>2?atoi(A[2]):-1,st=c>3?atoi(A[3]):0,sp=c>4?atoi(A[4]):1;
 C z;memset(&z,0,sizeof z);z.mx=6;z.k=14;z.far=22;z.n=24;
 #define CM(ax,ay,az,bx,by,bz,f0) z.a=v(ax,ay,az);z.b=v(bx,by,bz);z.fv=f0;
 #define LL(a1,b1,c1,a2,b2,c2) z.L=nrm(v(a1,b1,c1));z.L2=nrm(v(a2,b2,c2));
 switch(S){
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
 V ro=z.a,ta=z.b;V w=nrm(sub(ta,ro)),u=nrm(crs(w,v(0,1,0))),q=crs(u,w);static f val[N][N],dep[N][N];static int idm[N][N];
 for(int Y=0;Y<N;Y++)for(int X=0;X<N;X++){f sum=0,dm=0;int cnt[40]={0};
  for(int k=0;k<9;k++){f sX=((X+(k%3+.5f)/3)/N*2-1)*z.fv,sY=-((Y+(k/3+.5f)/3)/N*2-1)*z.fv;V rd=nrm(add(w,add(mul(u,sX),mul(q,sY))));f xx=sX/z.fv,yy=sY/z.fv;f t=S==7?4.2f:.5f;int id=SKY;
   for(int i=0;i<230;i++){PP=PF;f d=map(add(ro,mul(rd,t)));if(d<.0014f*(1+t*.25f)){id=ID;break;}t+=d*.88f;if(t>z.far)break;}
   f gu=GU,gv=GV;int gk=GK;f vl=0;
   if(id==SKY){if(S==0)vl=mix(1.2f,.35f,ss(.35f,1.05f,yy+.6f*(fbm(xx*1.5f+3,yy*5)-.5f)));else if(S==5){f r=hypotf(xx+.62f,yy-.68f);vl=r<.12f?1.2f:.22f*ss(.5f,.1f,r);if(h2(X*3,Y*5)>.994f&&yy>.1f)vl=1.2f;}}
   else{V p=add(ro,mul(rd,t));PP=PF;V n=grad(p),r=sub(rd,mul(n,2*dot(rd,n)));V ll=z.pt?nrm(sub(z.lp,p)):z.L;f df=fmaxf(dot(n,ll),0);PP=PF;f sh=df>0?shadow(add(p,mul(n,.015f)),ll,z.mx,z.k):0,a=ao(p,n),rim=powf(1-fmaxf(-dot(n,rd),0),2.2f)*fmaxf(dot(n,z.L2),0),lit=df*sh;
    if(S==1){f r2=len(sub(z.lp,p));lit*=cl(26/(r2*r2),0,1.4f);}
    switch(id){
    case METAL:vl=env(r)*.65f+.35f*lit+rim*2.2f+powf(fmaxf(dot(r,ll),0),18)*sh;if(S==5)vl=lit*.35f+rim*1.6f;break;
    case MAIL:case CLOTH:vl=lit*.45f*a+rim*1.6f;break;case DARK:vl=lit*.28f+rim*1.4f;break;case HOLE:case SIL:vl=0;break;
    case SKIN:vl=(lit*1.2f+.14f)*mix(.35f,1,a)+rim;break;case BEARD:vl=(lit*1.35f+.16f)*mix(.3f,1,a)+rim;break;case HAIR:vl=lit*.35f*a+rim;break;
    case SNOW:vl=(lit*1.6f+.10f)*mix(.5f,1,a);if(S==0){vl=mix(.14f,1.2f,sh)*(.6f+.9f*df);vl=mix(vl,1.1f,ss(9,20,t));}break;
    case APRON:vl=(.25f+lit*1.2f)*mix(.4f,1,a);break;case FLOUR:vl=(.38f+lit*1.1f)*mix(.5f,1,a);if(S==2)vl=(.10f+lit*1.5f)*mix(.4f,1,a);break;
    case STONE:vl=(lit*1.25f+.05f)*mix(.35f,1,a)*(.75f+.5f*fbm(p.x*5+p.z*3,p.y*6));break;
    case GROUND:if(S==5)vl=lit*.30f*(fbm(p.x*5,p.z*5)>.45f)+.02f;else{f x=p.x*2.2f;x-=floorf(x);vl=(x<.07f?0:(.05f+lit*1.0f))*(h2((int)(p.x*40+400),(int)(p.z*40+400))>.8f?1.6f:1);}break;
    case WALL:{f y=S==0?p.y*3.6f:S==7?p.x*1.5f:atan2f(p.x,p.z+.6f)*7;if(S==1&&p.y>2&&t<5.6f&&hypotf(p.x,p.z+.6f)<3)y=p.x*7;f k2=floorf(y);y-=k2;vl=(.06f+lit*(S==7?.60f:.95f))*mix(.5f,1,a);if(S==1)vl*=.75f;if(y<(S==7?.045f:.09f))vl*=.1f;if(S==7&&fabsf(sinf(p.y*5+h2((int)k2,3)*30+sinf(y*4)*1.2f))<.05f)vl*=.35f;break;}
    case ROOF:{f y=p.y*4.4f;f fy=y-floorf(y);vl=(.05f+lit*.75f)*(fy<.2f?.2f:1);break;}
    case WOOD:{f y=(S==3?p.z*2.2f+.05f*sinf(p.x*3):p.y*8);y-=floorf(y);vl=(S==5?lit*.35f+rim*.7f:lit*.95f*a+rim*1.2f+.04f)*(y<.14f?.35f:1);break;}
    case DOOR:{f x=p.x*5;x-=floorf(x);vl=x<.14f?0:lit*.5f+.08f;break;}case GLASS:vl=.05f;break;
    case HOUSE:if(S==4){f y=p.y*2.6f,x=p.x*1.3f+.5f*((int)floorf(y)&1);y-=floorf(y);x-=floorf(x);vl=(y<.10f||x<.05f)?.05f:(.05f+lit*.85f)*(.55f+.6f*h2((int)floorf(p.x*1.3f+.5f*((int)floorf(p.y*2.6f)&1)),(int)floorf(p.y*2.6f)));}else vl=lit*.45f+rim*.5f;break;
    case PLATE:{vl=(.35f+lit*.95f)*mix(.6f,1,a);if(poppyf(gu/1.05f,(gv-.35f)/1.05f)>.5f)vl=0;break;}
    case PAT:vl=pat(gk,gu,gv)>.5f?(.15f+lit*1.2f)*mix(.4f,1,a):0;break;case LIT:vl=1.25f;break;
    case CRUST:vl=(lit*.75f+.03f)*mix(.3f,1,a)*(.7f+.6f*fbm(p.x*7,p.z*7+p.y*4))+rim*.8f;break;
    case LETTER:{f x=(gu+.9f)*3.6f,y=(gv+.9f)*3.4f;int cx=(int)floorf(x),cy=(int)floorf(y);f fx=x-cx,fy=y-cy;int gx=(int)floorf(fx*4),gy=(int)floorf((1-fy)*6);vl=1.0f;if(GL((int)(h2(cx,cy)*8),gx,gy)&&h2(cx+7,cy)>.12f)vl=0;break;}
    case RED:vl=1.2f;break;default:vl=.3f*lit;}
    if(S==5&&id!=LIT&&id!=SIL&&id!=GROUND){V wl=sub(v(.35f,1.75f,.2f),p);f r2=dot(wl,wl);if(p.z>-.3f)vl+=.9f*fmaxf(dot(n,nrm(wl)),0)/(.4f+r2*.6f)*(id==METAL?1:.5f);}
    if(S==5&&id==GROUND&&p.z>-.4f){f q2=fmaxf(fabsf(p.x-.35f)-.75f-.25f*(p.z+.4f),fabsf(p.z-1.3f)-.9f);vl+=.55f*ss(.25f,-.1f,q2);}
    dm+=t;}
   if(id==SKY)dm+=34;cnt[id]++;sum+=cl(vl,0,1.25f);}
  int b=0;for(int i=1;i<40;i++)if(cnt[i]>cnt[b])b=i;val[Y][X]=sum/9;idm[Y][X]=b;dep[Y][X]=dm/9;}
 static unsigned char out[N][N];
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){f zz=ss(.13f,.80f,val[y][x]);if(zz<.08f)zz=0;if(zz>.90f)zz=1;out[y][x]=zz>(B[(y&3)*4+(x&3)]+.5f)/16;}
 for(int y=0;y<N-1;y++)for(int x=0;x<N-1;x++)for(int k=0;k<2;k++){int X=x+!k,Y=y+k,i1=idm[y][x],i2=idm[Y][X];f a=dep[y][x],b=dep[Y][X],th=i1==i2?.42f+.03f*fminf(a,b):.12f+.02f*fminf(a,b);if(fabsf(a-b)>th&&!(i1==i2&&(i1==SNOW||i1==GROUND))){f m=(val[y][x]+val[Y][X])*.5f;int near=a<b;if(val[y][x]>.62f&&val[Y][X]>.62f){if(near)out[y][x]=0;else out[Y][X]=0;}else if(m<.13f&&!(i1==HOLE||i2==HOLE||i1==SIL||i2==SIL)){if(near)out[y][x]=1;else out[Y][X]=1;}}}
 for(int y=0;y<N;y++)for(int x=0;x<N;x++){if(idm[y][x]==RED)out[y][x]=2;}
 if(S==2)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++)if(idm[y][x]!=RED&&(idm[y][x-1]==RED||idm[y][x+1]==RED||idm[y-1][x]==RED||idm[y+1][x]==RED))out[y][x]=0;
 if(S==1||S==2||S==6)for(int i=0;i<60;i++){int x=h2(i,3)*N,y=((int)(h2(i,4)*N)+(int)(F*(float)N/z.n*(1+(i&1))))%N;x=(x+(int)(3*sinf(T+i)))&127;if(idm[y][x]!=RED&&out[y][x]==0)out[y][x]=1;}
 char fn[64];sprintf(fn,"m/%d_%03d.raw",S,F);FILE*fp=fopen(fn,"wb");fwrite(out,1,N*N,fp);fclose(fp);}
}
'''
open('m.c','w').write((lib+new).replace('enum{ROOF=20','enum{ROOF=36').replace('cnt[40]','cnt[60]').replace('i<40;i++)if(cnt','i<60;i++)if(cnt'))
