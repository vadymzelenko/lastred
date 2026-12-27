# полное прохождение главы 3: ходит сам, решает загадки через интерфейс там, где это возможно
import sys
from h1lib import *
MODE=sys.argv[1] if len(sys.argv)>1 else 'true'
LG={'true':'ru-RU','quiet':'pl-PL'}[MODE]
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

    KS=['gray','glove','cellar','poppy','flower','prints','helped','letter','names','dyer']
    ev("([a,K])=>void begin({v:3,ch:3,F:{promise:1,stop:a?1:2,scarf:a?1:0,norma:1,skyQ:1,oak:1},K,place:'start',x:0,y:0})",[MODE=='true',KS]) if pg.goto(U+'glava3.html') and not w(1200) else 0
    w(1200);talk();print('шаг',ev('F.step'))
    use('sych');use('marta');use('hob');use('iva',{'any':['На дубе']});use('tim');use('lut');use('barrow');use('hob',{'any':['Прочитать вслух']});use('roman');use('roman');print('перенос заданий',ev('[F.step,F.norma,F.skyM,F.skyH,F.skyI,F.two,F.hobl,F.sign]'));use('iva');use('tim');print('небо',ev('F.skyDone'))
    ev("$('knots').click()");w(200);shot('jr');ev("$('jx').click()")
    walk(330,2,60);w(1800);talk();w(700);talk();print('монастырь',ev('[place,F.step]'));shot('ab')
    use('bellu');use('bed3');use('monk',{'any':['Вход откроет','языка нет','У колокола нет языка','Язык зарыт']});use('bed1',{'any':['Копать']});use('bed3',{'any':['Копать']});print('язык',ev('[F.c_talk,F.c_clap]'))
    for q in('st1','st2','st3'):use(q)
    use('slab');use('bellu',{'any':['Звонить']});print(ev('PZ?.id'))
    for _ in range(1500):
        if ev("!PZ||PZ.api.fin"):break
        if ev("PZ.api.v>.05&&PZ.api.th<0&&PZ.api.t-(PZ.api.pull||0)>.6||PZ.api.pull==null"):tap(75,75)
        w(20)
    shot('kol');w(2200);talk();w(300);talk();print('колокол',ev('F.step'))
    use('monk',{'any':['Ты звонил всю ночь','Молча']});print('молчан',ev('F.c_monk'))
    use('down');w(1200);talk();print('внизу',ev('!!ce'))
    def path(t):
        for x,y in t:
            for _ in range(6):
                c=ev("[ce.x,ce.y]")
                if c==[x,y]:break
                d=0 if y<c[1] else 2 if y>c[1] else 1 if x>c[0] else 3
                face(d);pg.click('#cu');w(480);talk();ev('ce?.lock')and w(500);talk()
    def face(d):
        while ev("ce.d")!=d:pg.click('#cr' if (d-ev("ce.d"))%4<3 else '#cl');w(330)
    def solve(k):
        w(150);talk();print(' ',ev('PZ?.id'),end=' ')
        if k=='teplo':
            for i in range(3):
                q=ev("i=>{const[c,r]=PZ.api.S.w[i],b=ZG.teplo.bx(c,r);return[b[0]+14,b[1]+9]}",i);tap(max(3,q[0]-30),q[1],q[0],q[1]);tap(q[0],q[1])
        if k=='zapah3':
            r=ev("(()=>{const b=$('pzc').getBoundingClientRect();return[b.left,b.top,b.width/150]})()");L=ev("NT[NG].filter((_,i)=>i%4==0)");M=lambda q:pg.mouse.move(r[0]+q[0]*r[2],r[1]+q[1]*r[2]);M(L[0]);pg.mouse.down()
            for q in L:M(q)
            M(ev("NT[NG].at(-1)"));pg.mouse.up()
        if k=='mera':
            W=(20,90);A=(70,80);B=(112,95);D=(125,138);V=(40,138)
            for a,c in((W,A),(A,B),(B,D),(A,B),(W,A),(A,B),(A,V)):tap(*a);tap(*c)
        if k=='eho':
            for x in(25,25,75):tap(x,145)
            for x in(25,75,125):tap(x,90);w(100)
        if k=='izraz':
            for i,c in enumerate(''.join(ev("IZ"))):
                if c=='#':tap(76+27.5*(i%8+.5),76+27.5*(i//8+.5))
        if k=='chern':
            q=ev("ZG.chern.pos(KTRUE)");s=ev("[PZ.api.S.x,PZ.api.S.y]");tap(s[0],s[1],q[0],q[1]);shot('ch');pg.click('#pzb button:nth-child(2)')
        if k=='horovod':
            ev("()=>{const A=PZ.api,g=[4,0,1,5,3,2];for(let i=0;i<5;i++){const j=A.S.o.indexOf(g[i]);if(j!=i)ZG.horovod.sw(A,i,j)}}")
        w(400);shot(k);w(1900);talk();w(400);talk();print(ev("[vats(),F.c_door||0,F.step,!!PZ]"))
    ev("F.scarf=F.scarf")
    P={'chern':[(7,8),(8,8)],'teplo':[(7,8),(7,7),(7,6),(7,5),(7,4),(6,4),(5,4),(4,4),(3,4),(2,4)],'zapah3':[(3,4),(3,5),(3,6),(2,6)],'mera':[(3,6),(3,7),(3,8),(2,8)],'eho':[(3,8),(3,7),(3,6),(3,5),(3,4),(4,4),(5,4),(6,4),(7,4),(8,4)],'izraz':[(7,4),(7,5),(7,6),(8,6)]}
    for k in P:
        path(([(6,8)] if k=='chern' else [])+P[k]);face(1 if k in('chern','eho','izraz') else 3);w(100);pg.click('#ca');solve(k)
    print('палочка',ev('F.c_stick'));path([(7,6),(7,5),(7,4),(6,4),(5,4)]);face(2);pg.click('#ca');w(200);talk({'any':['Зажечь']});w(700);talk();shot('fr');print('фреска',ev('F.c_fres'));face(0);pg.click('#ca');solve('horovod');w(2200);talk();print('дверь',ev('F.c_door'));path([(5,3)]);face(0);shot('ld');pg.click('#ca')
    for _ in range(6):w(700);talk()
    print('чан',ev('F.step'));path([(5,4),(6,4),(7,4),(7,5),(7,6),(7,7),(7,8),(6,8),(5,8)]);face(2);pg.click('#ca');w(1500);talk();print('наверху',ev('[place,F.step]'));use('monk')
    walk(210,424,60);w(1500);talk();w(1500);talk();print('село',ev('[place,F.step]'));shot('eve')
    use('home',{'any':['Войти','Сказать правду' if MODE=='true' else 'Промолчать']});w(1800);print('конец',ev("[F.end,F.c_truth,$('c3').textContent]"));shot('end')
    print(er,ev("Math.round((performance.now())/1000)"));mont(S,f'ui_{MODE}.png',h=560,cols=9)
