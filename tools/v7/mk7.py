# цветной финал: те же рендереры, но каждый пиксель знает, из чего он (класс краски)
import re
CLS=r'''
enum{C0,CSKY,CWAT,CGRS,CLEF,CROF,CSKN,CHAR_,CWOD,CSTN,CGLD,CSTL,CYEL,CBLU,CGRN,CORG,CVIO,CDRK,CLIT,CSNW,CBRD,CRED,CHSE,CDRM,CNGT,CTEA,CPNK};
'''
s=open('../k_d.c').read()
def r(a,b,n=1):
    global s
    assert a in s,a[:80];s=s.replace(a,b,n)
i=s.index("int main(");s=s[:i]+CLS+r'''
static int cls(int id,int gk,int X,int Y){
 switch(id){case SKY:return S==6?CNGT:CSKY;case GROUND:case SNOW:return S==6?CSTN:CGRS;case STONE:return CSTN;case HOUSE:return S==6?CLIT:CHSE;
 case WOOD:return S==0||S==6?CROF:CWOD;case FACE:case SKIN:return CSKN;case HAIR:return CHAR_;case BEARD:return CBRD;case METAL:return S==2?CGLD:CSTL;case MAIL:case PLATE:return CSTL;case CLOTH:case DARK:return CDRK;case LIT:return CLIT;
 case PAT:{if(S==0){static const int Q[]={CYEL,CTEA,CORG,CBLU,CGRN,CVIO,CYEL};return Q[gk%7];}if(S==1){static const int Q[]={CBLU,CYEL,CGRN,CORG,CTEA,CVIO,CPNK};return Q[gk%7];}return gk==0?CVIO:gk==4?CYEL:CBLU;}}return C0;}
'''+s[i:]
r("static int idm[N][N];","static int idm[N][N],gkm[N][N];")
r("int gk=GK;f vl;","int gk=GK;f vl;if(k==4||!k)gkm[Y][X]=gk;")
r('''sprintf(fn,"o/%02d_%03d.raw",S,F);''','''sprintf(fn,"f/k%d_%03d.raw",S,F);for(int y=0;y<N;y++)for(int x=0;x<N;x++)out[y][x]|=cls(idm[y][x],gkm[y][x],x,y)<<2;''')
open('k7.c','w').write(s)

s=open('../v6/m6.c').read()
r("static f map(V p){switch(S){","static f map0(V p){switch(S){")
i=s.index("static f map0(V p)");j=s.index("\n",i)
SC=r'''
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
static f m_doroga(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(-1.05f,.04f,1.2f));f h=who(c,0,1.75f,3.14159f-.15f,.04f*fabsf(sinf(T)),&m);U(h,m);}{V c=sub(p,v(-.02f,.04f,.7f));f h=who(c,1,1.6f,3.2f,.04f*fabsf(sinf(T+1)),&m);U(h,m);}{V c=sub(p,v(1.02f,.04f,1.0f));f h=who(c,10,1.65f,3.3f,.03f*fabsf(sinf(T+2)),&m);U(h,m);}
 for(int i=0;i<4;i++){static const f X[]={-3.0f,-1.1f,1.5f,3.4f},Z[]={-7.f,-9.5f,-8.2f,-7.4f};V c=sub(p,v(X[i],.1f,Z[i]));f h=hut(ry(c,.15f*(1-i)),1.0f,1.25f,.8f,&m);U(h,m);}*o=id;return d;}
static f m_vedra(V p,int*o){f d=1e9;int id=0,m;U(snowf(p),SNOW);{V c=sub(p,v(.3f,0,-1.1f));U(box(sub(c,v(0,1.5f,-.8f)),v(2.6f,1.5f,.8f),.02f),WALL);U(roof(v(c.z+.8f,c.y,c.x),1.05f,2.9f,2.9f,1.3f)*.7f,ROOF);U(box(sub(c,v(-1.0f,.95f,.03f)),v(.50f,.95f,.06f),.02f),DOOR);U(fmaxf(box(sub(c,v(-1.0f,1.0f,.03f)),v(.62f,1.06f,.10f),.02f),-box(sub(c,v(-1.0f,.93f,.03f)),v(.50f,.97f,.5f),0)),WOOD);{V q=sub(c,v(1.05f,1.55f,.03f));U(box(q,v(.42f,.42f,.04f),0),LIT);U(fmaxf(box(q,v(.52f,.52f,.08f),.01f),-fmaxf(fabsf(fabsf(q.x)-.21f)-.17f,fabsf(fabsf(q.y)-.21f)-.17f)),WOOD);}}
 for(int i=0;i<4;i++){V c=sub(p,v(-.1f+.72f*i,.04f,-.35f));f h=buck(c,&m);U(h,m);for(int j=0;j<3;j++){f a=j*2.1f+i,sw=.03f*sinf(T+i+j);U(cap(c,v(0,.4f,0),v(.16f*cosf(a)+sw,.85f+.12f*h2(i,j),.12f*sinf(a)),.03f,.02f),LEAF);U(ell(rz(sub(c,v(.20f*cosf(a)+sw,.80f,.12f*sinf(a))),a),v(.13f,.05f,.05f))*.7f,LEAF);}U(len(sub(c,v(.02f*sinf(T+i),1.0f+.08f*(i&1),.02f)))-.115f,PLATE);}
 {f a=.30f+.22f*sinf(T);V c=sub(p,v(-1.35f,.03f,.75f));c=ry(c,1.05f);V e=sub(c,v(0,.75f,0));e=rx(e,-a*ss(-.2f,.5f,e.y));c=add(e,v(0,.75f,0));f h=body(mul(c,1/1.6f),1,0,0,&m)*1.6f*.8f;U(h,m);}*o=id;return d;}
static f m_semya(V p,int*o){f d=1e9;int id=0,m;f g=p.y+.35f*(hypotf(p.x,p.z)*.35f)-.10f*fbm(p.x*2.4f,p.z*2.4f)-.32f*exp(-dot(p,p)*.6f);U(g*.6f,CRUST);f gr=PP;f h=.55f+.0f*gr;U(cap(p,v(0,.25f,0),v(.05f*sinf(T),.25f+h,0),.045f,.035f),LEAF);for(int s=-1;s<=1;s+=2){V q=rz(sub(p,v(s*.24f+.03f*sinf(T),.62f,.02f)),-s*.55f);U(ell(q,v(.26f,.075f,.10f))*.6f,LEAF);}
 {V q=sub(p,v(.05f*sinf(T),.92f,0));f k=ell(q,v(.15f,.20f,.15f))-.012f*cosf(atan2f(q.x,q.z)*4);U(k*.8f,RED);}
 {V c=sub(p,v(1.55f,-.10f,-.5f));f k=buck(mul(rz(c,.12f),1/1.25f),&m)*1.25f;U(k,m);}*o=id;return d;}
'''
s=s[:i]+SC+"static f WD;static int WH;\n"+s[i:]
r("static f map0(V p){switch(S){","static f map0(V p){switch(S){case 60:return m_nebo(p,&ID);case 61:return m_maki(p,&ID);case 62:return m_zabor(p,&ID);case 63:return m_doroga(p,&ID);case 64:return m_semya(p,&ID);case 66:return m_vedra(p,&ID);")
i=s.index("static f map0(V p)");j=s.index("\n",i);s=s[:j]+"\nstatic f map(V p){WD=1e9f;return map0(p);}"+s[j:]
s=s.replace("static f WD;static int WH;\n","",1);i=s.index("static f man(V p,f ph");s=s[:i]+"static f WD=1e9f;static int WH=0;\n"+s[i:]
i=s.index("static f body(V p,int k");j=s.index(" *o=id;return d*sc;}",i);s=s[:j]+" if(d*sc<WD){WD=d*sc;WH=k;}"+s[j:]
i=s.index("static f man(V p,f ph");j=s.index(" *o=id;return d;}",i);s=s[:j]+" if(d<WD){WD=d;WH=0;}"+s[j:]
i=s.index("int main(");s=s[:i]+CLS+r'''
static int cls(int id,int w,int X,int Y){int spring=S==60||S==61||S==62||S==66;
 int cl=w==0||w==20||w==3||w==10?CBLU:w==1?CGRN:w==2||w==19?CYEL:w==5||w==15?CVIO:w==12?CTEA:w==18?CDRK:CORG;
 switch(id){case SKY:return S==48||S==64||S==31?C0:CSKY;case SNOW:return S==66&&Y<78?C0:spring?CGRS:S==31?C0:CSNW;case GROUND:return CWOD;case CRUST:return S==31?CYEL:CWOD;case STONE:return CSTN;case WALL:case HOUSE:return CHSE;case ROOF:return CROF;case WOOD:return CWOD;case DOOR:return CTEA;case LEAF:case STEM:return CLEF;
 case SKIN:return S==61||S==49||S==44?CDRM:CSKN;case APRON:return S==61||S==49||S==44?CDRM:S==43?CSNW:C0;case HAIR:return S==60&&w!=3?CWOD:CHAR_;case BEARD:return w==9?CWOD:CBRD;case METAL:return w==10?CGLD:CSTL;case MAIL:return CSTL;case PLATE:return (X/9)&1?CYEL:CVIO;case LIT:return CLIT;case SIL:return S==31?CNGT:C0;
 case CLOTH:case DARK:return S==62?CBLU:S==61||S==49&&X<58&&Y>88?CWOD:cl;case PAT:case STRIPE:return w==10?CPNK:w==19?CORG:cl;}return C0;}
'''+s[i:]
r("static int idm[N][N];","static int idm[N][N],gkm[N][N];")
r("int gk=GK;f vl=0;","int gk=GK;f vl=0;if(k==4||!k)gkm[Y][X]=WH;")
r('''sprintf(fn,"m/%d_%03d.raw",S,F);''','''sprintf(fn,"f/m%d_%03d.raw",S,F);for(int y=0;y<N;y++)for(int x=0;x<N;x++)out[y][x]|=cls(idm[y][x],gkm[y][x],x,y)<<2;''')
L='LL(-.45f,.60f,.70f,1,.4f,-.3f)'
r(" switch(S){\n case 40:",f''' switch(S){{
 case 60:CM(.0f,.55f,7.6f,.1f,2.35f,0,.36f){L}z.far=22;break;
 case 61:CM(.15f,1.75f,7.4f,.15f,1.45f,-1,.34f){L}z.far=26;break;
 case 62:CM(.2f,1.55f,6.9f,.15f,1.75f,-1,.30f){L}z.far=20;break;
 case 63:CM(.0f,2.0f,8.0f,.0f,1.45f,-2,.36f){L}z.far=26;break;
 case 64:CM(.0f,1.0f,6.0f,.10f,.85f,0,.24f)LL(-.55f,.62f,.55f,1,.4f,-.4f)z.mx=3;z.k=20;break;
 case 66:CM(-.05f,1.75f,7.6f,-.02f,1.35f,0,.30f){L}z.far=18;break;
 case 40:''')
s=s.replace("S>=40&&S!=48","S>=40&&S!=48&&S!=64")
r("if(S>=40&&S!=48&&S!=64){if(id==APRON)","if(S>=40&&S!=48&&S!=64){if(id==WALL)vl=n.z>.4f?1.05f:.3f;if(id==ROOF){f y=p.y*5;y-=floorf(y);vl=y<.22f?.0f:df>.18f?1.0f:.45f;}if(id==STONE)vl=df>.25f?1.0f:.3f;if(id==LEAF){vl=df>.38f?1.0f:.05f;}if(id==DOOR){f x=p.x*5;x-=floorf(x);vl=x<.2f?0:.95f;}if(id==WOOD&&S>=60)vl=0;if(S>=60&&id==PLATE)vl=1.1f;if(id==STRIPE){f y=p.y*6;y-=floorf(y);vl=y<.5f?1:.0f;}if(id==APRON)")
s=s.replace("if(id==WOOD)vl=df>.5f?.45f:.05f;","if(id==WOOD)vl=S>=60?(df>.30f?1.0f:.1f):df>.5f?.45f:.05f;")
s=s.replace("if(S==48","if(S==64&&id==LEAF)vl=.25f+lit;if(S==48",1) if "if(S==48" in s else s
r("case RED:vl=1.2f;break;","case LEAF:vl=.2f+lit*1.2f;break;case RED:vl=1.2f;break;")
s=s.replace('(S==34||S==35||S>=40&&S!=48&&S!=64))for(int i=0;i<(S==41','(S==34||S==35||S>=40&&S!=48&&S<60||S==63))for(int i=0;i<(S==41')
open('m7.c','w').write(s)
