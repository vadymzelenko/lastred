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


    KS=['gray','glove','cellar','poppy','flower','prints','helped','letter','names','dyer','truth','stick']
    old=dict(promise=1,stop=1 if MODE=='true' else 2,norma=2 if MODE=='true' else 1,skyQ=1,oak=1,sky=1,c_truth=1 if MODE=='true' else 2,c_stick=1,hobl=2 if MODE=='true' else 0)
    pg.goto(U+'glava4.html');w(1200)
    ev("([F,K])=>void begin({v:3,ch:4,F,K,place:'start',x:0,y:0})",[old,KS]);w(1300)
    st=lambda:ev("[place,F.step,Math.round(me.x),Math.round(me.y),K.length]")
    def solve(id):
        for _ in range(40):
            if ev("PZ?.id")==id:break
            w(150)
        else:print('НЕТ ЗАГАДКИ',id,ev('PZ?.id'));return
        w(500);shot('g_'+id)
        if id=='baraban':
            for _ in range(4000):
                q=ev("(()=>{if(!PZ)return null;const A=PZ.api,R=RT4[A.S.r];if(A.fin)return 'fin';if(A.m=='ждём')return 1;if(A.m!='мы')return 0;const el=(A.t-A.t0)*1000,i=R.findIndex((b,i)=>!A.ok[i]);return i>=0&&el>=R[i]*BU-30?1:0})()")
                if q is None or q=='fin':break
                if q:tap(75,128)
                else:w(12)
        if id=='sledy':
            tap(20,20);w(200);r=ev("$('pzp').textContent");print('  мимо:',r);tap(75,150,60,120);w(150);shot('g_sl2');tap(105,18)
        if id=='tropa':
            w(3300)
            for _ in range(60):
                q=ev("PZ&&!PZ.api.fin?[PZ.api.S.i,PZ.api.S.p]:null")
                if not q:break
                n=q[1][q[0]+1];tap(6+23*(n%6)+11,8+23*(n//6)+11);w(90)
        if id=='led':
            for d in '03210321010':
                w(100)
                while ev("!!PZ?.api.an"):w(60)
                x,y=dict(zip('0123',((75,40),(120,80),(75,140),(20,80))))[d];tap(75,90,x if d in '13' else 75,y if d in '02' else 90);w(80)
        if id=='zveri':
            for x,y in((32,30),(127,137),(35,128),(110,65),(90,88)):tap(x,y);w(150)
        if id=='ugli':
            for i in ev("ZG.ugli.sol(PZ.api.S.c)"):
                p=ev("i=>ZG.ugli.pos(i)",i);tap(*p);w(150)
        for _ in range(60):
            if not ev("!!PZ"):break
            w(100)
        print('  ',id,'решено' if not ev('!!PZ') else 'НЕ РЕШЕНО')
        w(500);talk()
    pick={'any':['Рассказать про барабан']}
    n=0
    # утро: спросить обо всём
    for _ in range(40):
        if ev("$('dlg').hidden"):w(500)
        if ev("$('dlg').hidden"):break
        o=ev("(fin(),dl?.opts?dl.opts.slice():null)");ev("$('opts').children[0].click()");w(70)
    print('утро',st())
    for z in('sych','roman','marta','tim','hob','iva','lut'):use(z)
    walk(520,262,60);walk(600,290);walk(646,289);w(1500);talk();w(600);talk();print('опушка',st());shot('les')
    use('uzel');use('drov');use('drov')
    use('yan') if 0 else None
    def yan(ch):
        for _ in range(200):
            q=ev("npcs().find(n=>n[0]=='yan')")
            if not q:print('Яна нет');return
            ev("([x,y])=>{me.x=x<152?x-14:x+14;me.y=y+4}",q[1:3]);w(60)
            if ev("near?.[0]")=='yan':break
        ev("act()");w(250);talk({'any':ch})
    yan(['Уйти'])
    if MODE!='true':yan(['Отдать ему свою верёвку'])
    use('zveri');solve('zveri')
    if MODE=='true':
        ev("(me.x=20,me.y=232)");ev("key.ArrowLeft=1");w(900);ev("key.ArrowLeft=0");w(1300);print('в село',st())
        use('hob');walk(520,262,60);walk(600,290);walk(646,289);w(1500);talk();print('назад',st());yan(['Дать ему дверную ручку'])
    print('Ян',ev('[F.c_yan,F.c_rope]'));use('drov')
    use('dupl');solve('baraban');print('шаг',st());shot('les3')
    ev("(me.x=440,me.y=196)");w(200);ev("key.ArrowRight=1");w(1100);ev("key.ArrowRight=0");w(1000);talk();print('круги',st())
    # сначала ошибка, потом верно
    def kr(d,k):
        x,y=[(150,40),(292,140),(150,272),(8,140)][d];walk(*[(150,72),(262,140),(150,244),(38,140)][d]);K2=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'][d];ev("k=>key[k]=1",K2);w(900);ev("k=>key[k]=0",K2);w(900);talk();w(200);print('  круг',d,st(),ev('F.c_k'))
    kr(0,0);shot('krug')
    for d in(1,0,3,0,1):kr(d,1)
    print('чаща',st())
    use('kam');use('pepel');use('sledy');solve('sledy');use('pepel');shot('chasha');use('kam');solve('tropa');w(900);talk();print('река',st());shot('reka')
    use('prorub');use('lodka');use('led');solve('led');w(1200);talk();print('берег',st())
    walk(210,66);ev("key.ArrowUp=1");w(1000);ev("key.ArrowUp=0");w(1000);talk();print('костёр',st());shot('kos')
    use('mirk');solve('ugli');w(300);talk();w(900);talk();w(900);print('дорога',st(),ev("$('who').textContent"));shot('dor')
    for i in range(80):
        ev("key.ArrowUp=1");w(400)
        if ev("busy"):
            ev("key.ArrowUp=0");
            if ev("place=='doroga'&&F.step==7"):talk(); 
            w(500)
        if i in(6,22,34):shot('dor'+str(i))
        if ev("F.end||0"):break
    ev("key.ArrowUp=0");w(1500);print('конец',ev("[F.step,F.end,$('c1').textContent,$('c3').textContent]"));shot('end')
    ev("$('cb').children[0].click()");w(900);print('село',st());shot('vil')
    use('hob');use('yan') if MODE=='true' or 1 else 0;ev("$('knots').click()");w(300);shot('jr4')
    sv=ev("clean(JSON.parse(localStorage.getItem(KEY)))");print('сохранение',sv and [sv['ch'],sv['place'],len(sv['K'])])
    print(list(dict.fromkeys(er))[:5]);mont(S,'ui.png',h=440,cols=8)
