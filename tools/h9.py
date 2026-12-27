# полное прохождение главы 3: ходит сам, решает загадки через интерфейс там, где это возможно
import sys
from h1lib import *
MODE=sys.argv[1] if len(sys.argv)>1 else 'true'
LG={'true':'ru-RU','quiet':'pl-PL','en':'en-US'}[MODE]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_context(viewport={'width':360,'height':680},device_scale_factor=2,locale=LG,has_touch=True,is_mobile=True).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]))
    S=[];w=pg.wait_for_timeout;ev=pg.evaluate
    def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    def talk(pick={},n=90,snap=None):
        for i in range(n):
            if ev("$('dlg').hidden||!!PZ"):
                for _q in range(60):
                    w(120)
                    if ev("!!PZ||!$('dlg').hidden||!busy||!!(ce&&!ce.lock)||!$('card').hidden"):break
                w(420)
                if ev("($('dlg').hidden||!!PZ)"):return
            o=ev("(fin(),dl?.opts?dl.opts.slice():null)")
            t=ev("dl?.text||''");k=0
            if o:
                src=ev("[...$('opts').children].map(b=>b.textContent)")
                for i2,x in enumerate(o):
                    if any(ev("a=>tr(a)",q) in x for q in pick.get('any',[])):k=i2
            if snap and snap in t:shot('t_'+str(len(S)));
            z=ev("k=>{const o=$('opts').children[k];if(!o)return 1;const r=o.getBoundingClientRect(),e=document.elementsFromPoint(r.x+r.width/2,Math.min(innerHeight-2,r.y+r.height/2)),f=$('fade');return e.length&&!(f.className&&!(+$('dlg').style.zIndex>0))&&(e[0]==o||$('dlg').contains(e[0]))?1:e[0]?.id||0}",k)
            if z!=1:print('НЕ ВИДНО',z,t[:50])
            ev("k=>{const o=$('opts').children[k];if(o)o.click()}",k);w(60)
        print('ДОЛГО',ev("dl?.text"))
    def walk(x,y,lim=26):
        # поиск пути по сетке 5px средствами самой игры
        ok=ev("""([gx,gy])=>{const P0=P(),s=5,k=(x,y)=>x+','+y,sx=Math.round(me.x/s),sy=Math.round(me.y/s),Q=[[sx,sy]],pr={[k(sx,sy)]:null};let e=null;while(Q.length){const[a,b]=Q.shift();if(Math.hypot(a*s-gx,b*s-gy)<7){e=[a,b];break}for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]]){const c=a+i,d=b+j;if(!(k(c,d)in pr)&&!hits(c*s,d*s)){pr[k(c,d)]=[a,b];Q.push([c,d])}}}if(!e)return null;const R=[];while(e){R.push([e[0]*s,e[1]*s]);e=pr[k(...e)]}window.RT=R.reverse();return R.length}""",[x,y])
        if not ok:print('НЕТ ПУТИ',x,y,ev('[place,me.x,me.y]'));return False
        ev("""()=>{clearInterval(window.WI);let i=0,st=performance.now();window.WI=setInterval(()=>{if(busy||i>=RT.length){key.ArrowLeft=key.ArrowRight=key.ArrowUp=key.ArrowDown=0;if(i>=RT.length)clearInterval(WI);return}const[a,b]=RT[i],dx=a-me.x,dy=b-me.y;if(Math.hypot(dx,dy)<3.2){i++;return}key.ArrowLeft=dx<-1.2?1:0;key.ArrowRight=dx>1.2?1:0;key.ArrowUp=dy<-1.2?1:0;key.ArrowDown=dy>1.2?1:0},16)}""")
        for _ in range(lim*5):
            w(200)
            if ev("busy")or ev("key.ArrowLeft+key.ArrowRight+key.ArrowUp+key.ArrowDown==0&&Math.hypot(me.x-RT.at(-1)[0],me.y-RT.at(-1)[1])<9"):break
        ev("(clearInterval(WI),key.ArrowLeft=key.ArrowRight=key.ArrowUp=key.ArrowDown=0,0)");return True
    def use(n,pick={},**k):
        u=ev("n=>{const u=P().use.find(u=>u[0]==n&&(!u[5]||u[5]()));if(!u)return null;if(u[1])return[u[1],u[2]];const q=npcs().find(q=>q[0]==n);return[q[1],q[2]+4]}",n)
        if not u:print('НЕТ',n);return
        # подойти к ближайшей свободной точке
        q=ev("([x,y])=>{let b=null,m=1e9;for(let j=-26;j<27;j+=2)for(let i=-26;i<27;i+=2){const d=Math.hypot(i,j*1.25);if(d<m&&!hits(x+i,y+j)){m=d;b=[x+i,y+j,d]}}return b}",u)
        walk(q[0],q[1]);w(250);nr=ev("near?.[0]")
        if nr!=n:
            ev("([x,y])=>{me.x=x;me.y=y}",q[:2]);w(200);print('рядом',nr,'вместо',n,'->',ev("near?.[0]"))
        ev("act()");w(250);talk(pick,**k)
    def tap(x,y,x2=None,y2=None):
        r=ev("(()=>{const b=$('pzc').getBoundingClientRect();return[b.left,b.top,b.width/$('pzc').width*(ZG[PZ.id].hi?PZ.api.k:1)]})()")
        pg.mouse.move(r[0]+x*r[2],r[1]+y*r[2]);pg.mouse.down()
        if x2 is not None:pg.mouse.move(r[0]+x2*r[2],r[1]+y2*r[2],steps=4)
        pg.mouse.up();w(60)



    pg.add_init_script("window.MISS=new Set;addEventListener('DOMContentLoaded',()=>{const t=window.tr;window.tr=s=>{const r=t(s);if(LANG!='ru'&&/[а-яё]/i.test(r))MISS.add(s);return r}})")
    KS=['gray','glove','imya','plechi','truth']
    old=dict(promise=1,stop=1,norma=2,skyQ=1,oak=1,sky=1,truth=1,stick=1,hobl=0,c_imya=1,c_yan=2 if MODE=='true' else 1,c_drov=2 if MODE=='true' else 0,c_pod=1 if MODE=='true' else 2,c_vk=1 if MODE=='true' else 2,c_sk=1 if MODE=='true' else 0)
    pg.goto(U+'glava5.html');w(1200);ev("([F,K])=>void begin({v:3,ch:5,F,K,place:'start',x:0,y:0})",[old,KS]);w(1300)
    st=lambda:ev("[place,F.step,Math.round(me.x),Math.round(me.y),K.length]")
    def end(id):
        for _ in range(60):
            if ev("PZ?.id")!=id:break
            w(100)
        print('  ',id,'решено' if ev('PZ?.id')!=id else 'НЕ РЕШЕНО')
    def solve(id):
        for _ in range(60):
            if ev("PZ?.id")==id:break
            w(150)
        else:print('НЕТ ЗАГАДКИ',id,ev('PZ?.id'));return
        w(500);shot('g_'+id)
        if id=='stol':
            H=[[17+i*29,155] for i in range(5)];SE=[[17,62],[56,30],[95,30],[56,106],[95,106]]
            tap(*SE[0]);w(100);print('  ',ev("$('pzp').textContent"))
            for i,s in enumerate([1,0,3,2,4]):tap(*H[i]);w(80);tap(*SE[s]);w(80)
            print('  ',ev("$('pzp').textContent"));shot('g_stol2')
            tap(*SE[0]);w(80);tap(*SE[1]);w(80)
            tap(*SE[1]);w(60);tap(*SE[0]) if 0 else None
            if ev("!!PZ&&JSON.stringify(PZ.api.S.p)!='[0,1,3,2,4]'"):
                print('   поправка',ev("PZ.api.S.p"));ev("$('pzb').children[1].click()");w(100)
                for i,s in enumerate([0,1,3,2,4]):tap(*H[i]);w(80);tap(*SE[s]);w(80)
        if id=='chasy':
            B=lambda k:ev("k=>$('pzb').children[k].click()",k)
            B(1);w(100);print('  ',ev("$('pzp').textContent"));B(2);w(100);print('  ',ev("$('pzp').textContent"))
            r=ev("(()=>{const b=$('pzc').getBoundingClientRect();return[b.left,b.top,b.width/150]})()");import math
            P=lambda a:(r[0]+(75+math.cos(a)*50)*r[2],r[1]+(75+math.sin(a)*50)*r[2])
            a=0;pg.mouse.move(*P(a));pg.mouse.down()
            for _ in range(3000):
                m=ev("PZ.api.S.m")
                if m==260:break
                d=(260-m)%720;s=-1 if d>360 else 1;a+=s*(.5 if min(d,720-d)>20 else .12);pg.mouse.move(*P(a))
            pg.mouse.up();print('   время',ev("PZ.api.S.m"));B(2)
        if id=='vyveski':
            for i in range(5):
                q=ev("i=>{const Z=ZG.vyveski,A=PZ.api;return[Z.tr(A.S.o.indexOf(i)),Z.sl(i)]}",i);tap(q[0][0],q[0][1],q[1][0]+6,q[1][1]);w(120)
        if id in('ten','zam2'):
            for _ in range(200):
                q=ev("PZ&&!PZ.api.fin?[PZ.api.S.a,PZ.api.S.b]:null")
                if not q:break
                dx=max(-40,min(40,(0-q[0])/.022));dy=max(-40,min(40,(0-q[1])/.018));tap(75,60,75+dx,60+dy);w(60)
        if id=='zerkalo':
            for d in '0110001003333':ev("d=>PZ.key({code:['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'][d]})",int(d));w(230)
        if id=='zam1':
            tap(75,60,40,40);w(100);shot('g_z1')
            for n in range(4):
                d=ev("n=>PZ.api.S.d[PZ.api.S.o.indexOf(n)]",n);tap(25+d*33,148);w(120)
        if id=='zam3':ev("(()=>{const s=PZ.api.S;[[20,20],[120,20],[120,120],[20,120],[50,50],[90,50],[90,90],[50,90]].forEach((p,i)=>s.n[i]=p);PZ.api.h=-1})()");w(100);tap(70,70);w(200)
        if id=='zam4':
            for _ in range(6000):
                q=ev("(()=>{if(PZ?.id!='zam4')return null;const A=PZ.api,R=ZG.zam4.RT[A.S.r];if(A.fin)return 'fin';if(A.m=='ждём')return 1;if(A.m!='мы')return 0;const el=(A.t-A.t0)*1000,i=R.findIndex((b,i)=>!A.ok[i]);return i>=0&&el>=R[i]*BU-30?1:0})()")
                if q is None or q=='fin':break
                if q:tap(75,128)
                else:w(12)
        end(id)
    def go2(x,y,k,t=1000):
        walk(x,y,60);ev("k=>key[k]=1",k);w(t);ev("k=>key[k]=0",k);w(900);talk();w(300)
    for _ in range(50):
        if ev("$('dlg').hidden"):w(500)
        if ev("$('dlg').hidden"):break
        ev("(fin(),$('opts').children[0].click())");w(70)
    print('утро',st())
    for z in('roman','marta','tim','hob','lut','home'):use(z)
    walk(520,262,60);walk(600,290);go2(636,289,'ArrowRight');print('ворота',st());shot('vor')
    use('vorota');use('kalit');w(700);talk();w(500);print('улица',st());shot('ul')
    use('dama');use('stolu');use('resh');use('semya');solve('stol');w(700);talk();print('ключ',st())
    use('lavka');solve('vyveski');w(500);talk();use('sonya');w(1500);talk();use('pr1');shot('ul2')
    go2(556,166,'ArrowUp');print('площадь',st());shot('pl')
    use('toDvor');use('strazh');use('fonar');use('pr2');use('pr3');print('прятки',ev("[F.c_p1,F.c_p2,F.c_p3]"))
    go2(280,440,'ArrowDown');print('назад',st());use('dama');go2(556,166,'ArrowUp')
    use('bash');solve('chasy');w(900);talk();print('часы',st());shot('pl2')
    use('toDvor');w(1500);talk();w(500);print('дворец',ev("[ce.x,ce.y,ce.d]"));shot('dv')
    def turn(d):
        while ev("ce.d")!=d:ev("ce.turn(1)");w(330)
    def fwd(n=1):
        for _ in range(n):ev("ce.step()");w(480)
    def act():ev("$('ca').click()");w(300)
    turn(0);fwd(1);turn(3);fwd(2);print(ev("[ce.x,ce.y,ce.l&&ce.l[0]]"));act();talk();solve('ten');w(900);talk();shot('dv2')
    turn(1);fwd(2);turn(0);fwd(2);turn(3);fwd(2);act();talk();turn(1);fwd(4);act();talk();turn(3);fwd(2);turn(0);fwd(2);print(ev("[ce.x,ce.y,ce.l&&ce.l[0]]"));act();talk();solve('zerkalo');w(900)
    shot('dv3');talk();w(1500);talk();print('память',ev("[F.c_lico,K.length]"))
    turn(0);fwd(3);print(ev("[ce.x,ce.y,ce.l&&ce.l[0]]"));act();talk()
    for z in('zam1','zam2','zam3','zam4'):solve(z);w(900);talk()
    w(2500);print('дверь',ev("[F.c_dv,F.step,ce.l&&ce.l[0]]"));shot('dv4');fwd(1);print(ev("[ce.x,ce.y,ce.l&&ce.l[0]]"));act()
    for _ in range(160):
        w(150)
        if ev("F.end||0"):break
        if ev("$('dlg').hidden"):continue
        if ev("$('who').textContent.length>0&&pWho=='ilva'"):shot('ilva') if 'ilva' not in S else 0
        ev("(fin(),$('opts').children[0]?.click())")
    w(1500);print('конец',ev("[F.step,F.end,F.c_var||0,F.c_zov,$('c1').textContent,$('c3').textContent]"));shot('end')
    ev("$('cb').children[0].click()");w(900);print('город',st());shot('pl3');use('strazh');use('toDvor')
    ev("$('knots').click()");w(300);shot('jr5');ev("$('jx').click()")
    if MODE!='true':
        go2(280,440,'ArrowDown');go2(24,236,'ArrowLeft');go2(20,276,'ArrowLeft');print('в село',st());use('hob');use('yan');print('Ян',ev('F.c_yan'))
    print('без перевода',ev("[...MISS].slice(0,12)"))
    print(list(dict.fromkeys(er))[:5]);mont(S,'ui.png',h=440,cols=8)
