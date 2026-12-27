# полное прохождение главы 3: ходит сам, решает загадки через интерфейс там, где это возможно
import sys
from h1lib import *
MODE=sys.argv[1] if len(sys.argv)>1 else 'true'
LG={'true':'ru-RU','quiet':'pl-PL','en':'en-US'}[MODE]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_context(viewport={'width':360,'height':680},device_scale_factor=2,locale=LG,has_touch=True,is_mobile=True).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]))
    S=[];SH=0;w=pg.wait_for_timeout;ev=pg.evaluate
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
    FIN={'true':0,'quiet':1,'en':2}[MODE]
    old=dict(promise=1,stop=1,norma=2,imya=1,yan=1,drov=2,c_yan=1 if MODE=='en' else 2,c_drov=2,vk=1,c_var=1,c_zov=2 if MODE=='en' else 1,c_vyv=1,c_da=1,c_t1=1,c_t2=1,c_t3=1,c_lico=1,c_ten=1,c_zer=1,c_dv=1,step=6,end=1)
    # конец главы 5: через дворец
    pg.goto(U+'glava5.html');w(900);ev("([F,K])=>localStorage.setItem('krasny-1',JSON.stringify({v:3,ch:5,F,K,place:'ploshad',x:280,y:182,ts:1}))",[old,['gray','glove','imya','stol']]);pg.goto('about:blank');pg.goto(U+'glava5.html#c');w(1700)
    ev("void run(T.toDvor)");w(500);ev("fin?.()");w(200);ev("$('opts').children[0].click()");w(3000)
    st=lambda:ev("[place,F.step,Math.round(me.x),Math.round(me.y),K.length,CH]")
    def end(id):
        for _ in range(60):
            if ev("PZ?.id")!=id:break
            w(100)
        print('  ',id,'решено' if ev('PZ?.id')!=id else 'НЕ РЕШЕНО')
    def solve(id):
        for _ in range(60):
            if ev("PZ?.id")==id:break
            if ev("!!dl&&!$('dlg').hidden"):ev("(fin(),$('opts').children[0]?.click())")
            w(120)
        else:print('НЕТ ЗАГАДКИ',id,ev('PZ?.id'));return
        w(500);shot('g_'+id)
        if id=='znamya':
            for k in range(16):
                q=ev("""k=>{const S=PZ.api.S,Z=ZG.znamya;if(S.o[k]!=k){const j=S.o.indexOf(k);return[j,k]}return null}""",k)
                C=lambda i:(8+(i&3)*24+12,8+(i>>2)*24+12)
                if q:tap(*C(q[0]),*C(q[1]));w(40)
            for k in range(16):
                for _ in range(4):
                    if ev("k=>!PZ||PZ.id!='znamya'||PZ.api.fin||PZ.api.S.r[k]==0",k):break
                    tap(*C(k));w(40)
        if id=='shov':
            for n in [1,0,3,2,1,5,0,6,1,7,2,4,3,5,2]:
                x,y=ev("n=>SV.n[n]",n);tap(x,y);w(60)
        if id=='luch':
            for i,v in enumerate([0,1,1,1,1,0,0,0,0,0]):
                q=ev("i=>PZ?.id=='luch'&&!PZ.api.fin?[PZ.api.S.s[i],...LU.m[i]]:null",i)
                if q and q[0]!=v:tap(9+q[1]*22+11,16+q[2]*22+11);w(60)
        if id=='palochki':
            for _ in range(20):
                q=ev("""()=>{if(PZ?.id!='palochki'||PZ.api.fin)return null;const S=PZ.api.S,Z=ZG.palochki,D=(L,x,y)=>{const[a,c,d,e]=L,vx=d-a,vy=e-c,t=cl(((x-a)*vx+(y-c)*vy)/(vx*vx+vy*vy),0,1);return Math.hypot(x-a-vx*t,y-c-vy*t)};for(let i=2;i<PK.length;i++){if(S.n.includes(i)||Z.top(S,i)>=0)continue;let b=null,m=-1;for(let k=1;k<20;k++){const x=PK[i][0]+(PK[i][2]-PK[i][0])*k/20,y=PK[i][1]+(PK[i][3]-PK[i][1])*k/20,o=Math.min(99,...PK.map((L,j)=>j<2||j==i||S.n.includes(j)?99:D(L,x,y)));if(o>m){m=o;b=[x,y]}}return b}}""")
                if not q:break
                tap(*q);w(80)
        if id=='verevka':
            for k in range(7):
                a=ev("k=>vH(PZ.api.S.o.indexOf(k))",k);b=ev("k=>vP(k)",k);tap(a[0]+15,a[1]+14);w(50);tap(b[0]+15,b[1]+14);w(50)
            shot('g_ver2');ev("$('pzb').children[1].click()")
        if id=='sani':
            for i,(x,y) in enumerate([(0,0),(2,0),(0,1),(3,1),(1,2)]):
                q=ev("i=>[SNH[i][0]+SN[i][0][0]*12+6,SNH[i][1]+SN[i][0][1]*12+6,SN[i][0][0],SN[i][0][1]]",i)
                tap(q[0],q[1],30+(x+q[2])*18+9,8+(y+q[3])*18+9+10);w(120)
        end(id)
    def go2(x,y,k,t=1000):
        walk(x,y,60);ev("k=>key[k]=1",k);w(t);ev("k=>key[k]=0",k);w(900);talk();w(300)
    print('начало',st());talk();w(400);print('после вступления',st());shot('kr')
    go2(20,250,'ArrowLeft');print('город',st())
    for z in('strazh','fonar'):use(z)
    use('toDvor');w(900);print('обратно',st())
    use('palat');use('kotel');use('vyshka');go2(250,46,'ArrowUp');print('рано',st())
    use('znam');solve('znamya');solve('shov');w(600);talk();print('знамя',st());use('vyshka');solve('luch');w(500);talk();use('znam');print('луч',st());shot('kr2')
    go2(250,46,'ArrowUp');print('метель',st())
    use('stolb');use('m1');use('h1');use('m2')
    use('h3');use('h4');use('m3');solve('palochki');w(500);talk();print('места',ev('mest()'),st())
    use('h5');use('h2');use('stolb');solve('verevka');w(500);talk();print('день',st());shot('mt')
    go2(450,736,'ArrowDown');print('край',st());use('znam');solve('sani');w(400);talk();print('сани',ev('F.g_sh'),st());shot('kr3')
    go2(250,46,'ArrowUp');go2(450,34,'ArrowUp',900);print('тропа',st());shot('tr')
    # один раз обернуться
    ev("key.ArrowUp=1");w(1500);ev("(key.ArrowUp=0,key.ArrowDown=1)");w(1400);ev("key.ArrowDown=0");w(600);print('обернулся',ev("$('txt').textContent.slice(0,40)"));talk();w(900);talk()
    n0=0
    for i in range(1500):
        if ev("place!='tropa'"):break
        if ev("!$('dlg').hidden||busy"):ev("(key.ArrowUp=0)");talk(n=6);w(150);continue
        s=ev("TR.stop");ev("([u,x])=>{key.ArrowUp=u;const c=150+26*Math.sin(me.y*.013);key.ArrowLeft=me.x>c+8?1:0;key.ArrowRight=me.x<c-8?1:0}",[0 if s else 1,0]);n0+=1 if s else 0;w(60)
    ev("key.ArrowUp=key.ArrowLeft=key.ArrowRight=0");w(800);talk();w(1500);talk();print('тихо',st(),'пауз',n0);shot('ti')
    use('cvetok');use('ilvap');use('sych');print('сыч',st());use('ilvap')
    walk(170,196);w(200);ev("me.y=190");w(200);print(ev('near?.[0]'));ev("act()")
    for _ in range(300):
        w(90)
        if ev("F.end||0"):break
        if ev("$('dlg').hidden"):continue
        o=ev("(fin(),dl?.opts?.length||0)");k=0
        if ev("dl?.opts?.length==4"):k=FIN
        if ev("pWho=='mirk6'") and 'mk' not in S:shot('mk')
        ev("k=>$('opts').children[k]?.click()",k)
    w(1500);print('конец',ev("[F.step,F.end,F.g_fin,$('c1').textContent,$('c3').textContent]"));shot('end')
    ev("$('cb').children[1].click()");w(700);print('снова выбор',st(),ev("[F.g_fin||0,F.end]"));ev("act()")
    for _ in range(200):
        w(90)
        if ev("F.end||0"):break
        if ev("$('dlg').hidden"):continue
        ev("(fin(),0)");k=(FIN+1)%3 if ev("dl?.opts?.length==4") else 0;ev("k=>$('opts').children[k]?.click()",k)
    w(1300);print('второй',ev("[F.g_fin,K.length]"));ev("$('cb').children[0].click()");w(700);shot('ti2');use('sych');use('ilvap');use('cvetok')
    go2(170,290,'ArrowDown');print('после',st());use('znam');ev("$('knots').click()");w(300);shot('jr6')
    print('без перевода',ev("[...MISS].slice(0,12)"));print(list(dict.fromkeys(er))[:5]);mont(S,'ui.png',h=440,cols=9)
