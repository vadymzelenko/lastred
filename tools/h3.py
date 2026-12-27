# полное прохождение главы 2: ходит сам, решает загадки через интерфейс там, где это возможно
import sys
from h1lib import *
MODE=sys.argv[1] if len(sys.argv)>1 else 'name'
LG={'name':'ru-RU','hand':'pl-PL'}[MODE]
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
                w(160)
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
    pg.goto(U+'glava2.html');w(1100);pg.click('#cb button');w(1300);talk();print('шаг',ev('F.step'))
    use('marta');use('tim');use('lut');use('hob');use('post')
    walk(330,2,60);w(1500);talk();print('дорога',ev('[place,F.step]'))
    # идём по дороге шагами
    for s in range(60):
        if ev("place")!='road':break
        q=ev("(()=>{const q=roadAt(me.x,me.y,34);return[q.x,q.y]})()");walk(q[0],max(q[1],-2),4);w(60);talk()
        if s==9:shot('r1')
        if s==19:shot('r2')
    if ev("place")=='road':ev("me.y=5");w(300)
    w(1700);talk();print('двор',ev('[place,F.step,F.prints,F.lost]'))
    use('rpost') if 0 else None
    use('mdoor');use('chute',{'any':['Камень']});use('signs');use('chute',{'any':['Вывеску','Трактир']});print('открыто',ev('[F.step,F.sgn]'))
    use('letters');print(ev('PZ?.id'));
    for y in range(12,112,7):tap(6,y,144,y)
    w(2900);shot('sito');w(300);talk();print('письмо',ev('F.hobl'))
    use('stall');print(ev('PZ?.id'))
    for c in 'URRDRRUULULUUURRRR':ev("c=>PZ.key({code:'Arrow'+c})",{'U':'Up','D':'Down','L':'Left','R':'Right'}[c]);w(40)
    w(1300);talk();use('apple');print('норма',ev('F.norma'))
    use('mdoor');w(1500);talk();print('внутри',ev('!!ce'),ev('F.step'))
    def path(t):
        # поворот и шаг через кнопки
        for x,y in t:
            for _ in range(5):
                c=ev("[ce.x,ce.y,ce.d]")
                if c[:2]==[x,y]:break
                d=0 if y<c[1] else 2 if y>c[1] else 1 if x>c[0] else 3
                while ev("ce.d")!=d:
                    pg.click('#cr' if (d-ev("ce.d"))%4<3 else '#cl');w(330)
                pg.click('#cu');w(430);talk()
    def face(d):
        while ev("ce.d")!=d:pg.click('#cr' if (d-ev("ce.d"))%4<3 else '#cl');w(330)
    path([(2,9),(3,9),(4,9)]) if 0 else None
    path([(1,8),(1,7),(2,7),(3,7),(4,7),(5,7)]);shot('f1');path([(5,6),(5,5),(5,4),(5,3),(4,3),(3,3)]);face(0);pg.click('#ca');w(300);talk();print(ev('PZ?.id'))
    for k,(hx,hy),(tx,ty) in (('M',(52,18),(48,71)),('L',(90,20),(76,85)),('S',(22,18),(91,63))):tap(hx,hy,tx,ty+4)
    w(500);shot('gear');w(1900);talk();print('ход',ev('[F.gears,JSON.stringify(PZ?.api.S)]'))
    path([(2,3)]);face(3);pg.click('#ca');w(300);talk({'any':['Держать и ждать','Обернуться']},n=6);w(1500)
    for _ in range(14):
        w(700);talk({'any':['Держать и ждать','Не оборачиваться']},snap=ev("tr('Кто-то проходит у тебя за спиной.')")[:12])
        if ev("F.lever"):break
    w(1200);talk();print('рычаг',ev('F.lever'));path([(3,3),(4,3),(5,3),(5,2)]);face(0);pg.click('#ca');w(300);talk();w(2600);talk();print('этаж2',ev('[F.up,!!ce,ce?.x,ce?.y]'))
    path([(3,4),(2,4),(2,3),(2,2)]);face(3);shot('g1');pg.click('#ca');w(300);talk();print(ev('PZ?.id'));shot('pyat')
    # решаем пятнашки поиском
    mv=ev("""()=>{const st=PZ.api.S.a.join(''),g='012345678',Q=[st],pr={[st]:null};while(Q.length){const s=Q.shift();if(s==g)break;const z=s.indexOf('8');for(const i of[z%3?z-1:-1,z%3<2?z+1:-1,z-3,z+3]){if(i<0||i>8)continue;const a=[...s];a[z]=a[i];a[i]='8';const t=a.join('');if(!(t in pr)){pr[t]=[s,i];Q.push(t)}}}const R=[];let s=g;while(pr[s]){R.push(pr[s][1]);s=pr[s][0]}return R.reverse()}""");print('ходов',len(mv))
    for i in mv:tap(i%3*100+50,i//3*100+50);w(40)
    w(900);shot('pyat2');w(2300);talk();pg.click('#ca');w(300);talk();print(ev('PZ?.id'))
    P2=[(3,1)] if MODE=='hand' else [(0,2)]
    for a,c in P2:
        for i in(a,c):tap(20+i%2*140+60,130+i//2*66+27)
    shot('imya');pg.click('#pzb button:nth-child(2)');w(1300);talk();print('имя',ev('F.name'))
    path([(2,3),(2,4)]);face(3);pg.click('#ca');w(300);talk({'any':['Серая хворь' if MODE=='name' else 'Мак на двери','Отпустить']});print('весы',ev('[F.gave,K.join()]'))
    path([(2,3),(3,3),(3,2)]);face(0);pg.click('#ca');w(1800);talk({'any':['Остановить камень рукой'] if MODE=='hand' else ['Назвать его по имени']},n=120,snap=ev("tr('Двести десять. Отойди от камня.')")[:10]);w(1200);talk();w(600);talk();print('камень',ev('[F.stop,F.step,place,busy]'))
    shot('y7');use('roman');w(1200);talk();w(2600);talk();print('село',ev('[place,F.step]'));shot('v8');use('marta',snap=ev("tr('Не знаю. Дверь понравилась.')" if MODE=='hand' else "tr('Дверь покрашена.')")[:9]);w(300);talk();print('встреча',ev('[F.step,F.gave,K.join()]'))
    use('hob',{'any':['Прочитать вслух']});use('roman');use('sych');use('tim');ev("F.s3=1");use('tim');use('post',{'any':['Туда']});print('ук',ev('F.sign'))
    use('window');w(1800);print('конец',ev("[F.end,$('card').hidden,$('c3').textContent]"));shot('end')
    print(er);mont(S,f'ui_{MODE}.png',h=560,cols=9)
