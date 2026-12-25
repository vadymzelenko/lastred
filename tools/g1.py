from playwright.sync_api import sync_playwright
from PIL import Image
import sys
VP={'width':390,'height':740}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport=VP,device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    pg.route('**/*googleapis*/**',lambda r:r.abort())
    pg.goto('http://localhost:8123/glava1.html');pg.wait_for_timeout(1500);S=[]
    def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    shot('0card');pg.evaluate("""()=>{window.SOLVED=[];setInterval(()=>{if(!PZ)return;const Z=ZG[PZ.id],A=PZ.api;if(PZ.id=='ryba'){if(!A.st||A.st=='b')Z.down(A)}else if(!A.dn){A.dn=1;if(PZ.id=='zapahi')setTimeout(()=>{for(const[j,b]of[[0,0],[1,1],[2,5]]){Z.down(A,...Z.home(j));const q=Z.bx(b);Z.move(A,q[0],q[1]);Z.up(A,q[0],q[1])}SOLVED.push('zapahi')},500);if(PZ.id=='uzly')setTimeout(()=>{A.S.n=[[20,20],[120,20],[120,120],[20,120],[50,50],[90,50],[90,90],[50,90]];A.h=0;Z.up(A);SOLVED.push('uzly')},500)}},120)}""");pg.evaluate("setLang('ru')");pg.click('#cb button');pg.wait_for_timeout(1900);shot('1sych')
    log=[]
    def talk(ch=0,mx=60):
        for _ in range(mx):
            if pg.evaluate('!busy'):return
            if pg.evaluate("!$('pnt').hidden"):return
            r=pg.evaluate("(c)=>{if(!dl)return 0;if(!dl.done)fin();const o=$('opts').children;const t=(dl.who||'*')+': '+dl.text+(dl.opts?' ['+dl.opts.join('|')+']':'');o[Math.min(c,o.length-1)].click();return t}",ch)
            if r:log.append(r)
            pg.wait_for_timeout(60)
    talk();shot('2hut')
    reach=pg.evaluate("""()=>{const R={};for(const[pl,sx,sy]of[['hut',73,188],['village',147,186]]){place=pl;const s=new Set([sx+','+sy]),q=[[sx,sy]];while(q.length){const[x,y]=q.pop();for(const[a,b]of[[3,0],[-3,0],[0,3],[0,-3]]){const X=x+a,Y=y+b,k=X+','+Y;if(!s.has(k)&&!hits(X,Y)&&(pl=='hut'||fogAt(X,Y)<.95)){s.add(k);q.push([X,Y])}}}
      R[pl]=PL[pl].use.map(u=>{let m=99;for(const k of s){const[x,y]=k.split(',').map(Number);m=Math.min(m,Math.hypot(x-u[1],(y-u[2])*1.25))}return u[0]+(m<u[3]+2?'':' НЕТ '+m.toFixed(0))});const g=[...s].map(k=>k.split(',').map(Number)).filter(k=>Math.abs(k[0]-330)<20).map(k=>k[1]);R[pl+'_minY']=Math.min(...g)}place='hut';return R}""");print(reach)
    def use(n,ch=0,pl=None):
        ok=pg.evaluate("""([n])=>{const u=PL[place].use.find(u=>u[0]==n);let best=null,m=99;for(let y=u[2]-24;y<u[2]+30;y+=1)for(let x=u[1]-26;x<u[1]+27;x+=1){const q=Math.hypot(x-u[1],(y-u[2])*1.25);if(q<m&&!hits(x,y)){m=q;best=[x,y]}}me.x=best[0];me.y=best[1];return m}""",[n]);pg.wait_for_timeout(120)
        nr=pg.evaluate('near&&near[0]')
        if nr!=n:print('!! near',n,nr,ok)
        pg.evaluate("n=>{run(()=>T[n]())}",n);pg.wait_for_timeout(80);talk(ch)
    def goto(x,y,pl,wait=1100):pg.evaluate("([p,x,y])=>{run(()=>go(p,x,y))}",[pl,x,y]);pg.wait_for_timeout(wait)
    pg.keyboard.down('ArrowRight');pg.wait_for_timeout(700);pg.keyboard.up('ArrowRight');print('walk',pg.evaluate('[me.x,me.y]'))
    use('shelf');use('mirror');use('stove');use('sych');use('buckets');print('step',pg.evaluate('F.step'))
    pg.evaluate("me.x=73;me.y=188");pg.keyboard.down('ArrowDown');pg.wait_for_timeout(700);pg.keyboard.up('ArrowDown');pg.wait_for_timeout(1200);print(pg.evaluate('[place,me.x,me.y]'));pg.wait_for_timeout(4500);shot('3village')
    use('marta');
    for n,(x,y) in dict(well=(338,250),forge=(500,262),pond=(420,470),oak=(170,425),graves=(430,140),martah=(322,362)).items():
        pg.evaluate("([x,y])=>{me.x=x;me.y=y}",[x,y]);pg.wait_for_timeout(250);shot('v_'+n)
    use('tim',2);shot('4x');pg.evaluate("void run(()=>T.tim())");pg.wait_for_timeout(900);shot('5tim');talk()
    use('hob',1);use('hob',0);use('iva');use('iva');use('marta',0);use('tim',0);use('lut');use('lut');pg.wait_for_timeout(30000);talk();use('oak');use('iva',0);use('bowl');use('dog',0);use('stone');pg.wait_for_timeout(600);shot('6dog')
    print('step',pg.evaluate('[F.step,F.skyDone,F.two,F.dog,K.length]'))
    use('marta');goto(73,188,'hut');use('sych');print('step',pg.evaluate('F.step'))
    pg.evaluate("void run(()=>T.hatch())");pg.wait_for_timeout(200);
    pg.evaluate("$('opts').firstChild?.click()||(fin(),$('opts').firstChild.click())");pg.wait_for_timeout(1300);shot('7cel')
    def c(k):
        pg.evaluate({'l':'void ce.turn(-1)','r':'void ce.turn(1)','u':'void ce.step()'}[k]);pg.wait_for_timeout(420)
        for _ in range(8):
            if pg.evaluate('!!dl'):pg.evaluate("(fin(),$('opts').firstChild.click())");pg.wait_for_timeout(100)
    for k in 'uu':c(k)
    c('r');shot('8cel')
    for k in 'uurulu':
        c(k)
    print('cel',pg.evaluate('ce&&[ce.x,ce.y,ce.d]'))
    # путь: (3,3)->(1,3)->(1,5)->(7,5)->(7,3)?->J
    def face(d):
        while pg.evaluate('ce.d')!=d:c('r')
    from collections import deque
    CM=['#########','#S..#..J#','###.#.###','#...#...#','#.###.#.#','#.......#','#########']
    def path(a,t):
        q=deque([a]);pr={a:None}
        while q:
            u=q.popleft()
            if u==t:break
            for i,(dx,dy) in enumerate([(0,-1),(1,0),(0,1),(-1,0)]):
                n=(u[0]+dx,u[1]+dy)
                if CM[n[1]][n[0]]!='#' and n not in pr:pr[n]=(u,i);q.append(n)
        o=[];
        while pr.get(t):o.append(pr[t][1]);t=pr[t][0]
        return o[::-1]
    a=tuple(pg.evaluate('[ce.x,ce.y]'));P=path(a,(7,1));print('path',P)
    for i,d in enumerate(P):
        face(d);
        if i==len(P)-1:shot('9jar')
        c('u')
    pg.wait_for_timeout(2600);talk();pg.wait_for_timeout(1500);talk();print('step',pg.evaluate('[F.step,F.crown,place,busy,SOLVED,F.smell]'))
    pg.evaluate('void run(()=>T.chest())');pg.wait_for_timeout(600);talk();pg.wait_for_timeout(2200);talk();print('chest',pg.evaluate('[F.chest,SOLVED,F.fish]'))
    use('sych',0);goto(147,186,'village');use('marta');pg.wait_for_timeout(300);print('paint',pg.evaluate("$('pnt').hidden"))
    bx=pg.eval_on_selector('#pcv','e=>{const b=e.getBoundingClientRect();return[b.left,b.top,b.width]}');q=bx[2]/128
    pg.mouse.move(bx[0]+25*q,bx[1]+10*q);pg.mouse.down()
    for i in range(9):
        y=10+i*13;pg.mouse.move(bx[0]+(104 if i%2==0 else 24)*q,bx[1]+y*q,steps=8);pg.mouse.move(bx[0]+(104 if i%2==0 else 24)*q,bx[1]+(y+13)*q,steps=2)
        if i==5:shot('Apaint')
    pg.mouse.up();pg.wait_for_timeout(1500+600);shot('Bred');pg.wait_for_timeout(2600);talk(2);print('step',pg.evaluate('F.step'))
    goto(73,188,'hut');use('sych',0);print('step',pg.evaluate('[F.step,K.length]'));goto(330,60,'village');pg.wait_for_timeout(300);shot('Cnorth')
    pg.keyboard.down('ArrowUp');pg.wait_for_timeout(1500);pg.keyboard.up('ArrowUp');talk(0,8);pg.wait_for_timeout(1500);shot('Dend');print('end',pg.evaluate("[F.end,me.y,$('card').hidden]"))
    pg.reload();pg.wait_for_timeout(1200);pg.click('#cb button');pg.wait_for_timeout(900);pg.click('#knots');pg.wait_for_timeout(200);shot('Ejr');pg.click('#jx');pg.evaluate("me.x=30;me.y=300");pg.wait_for_timeout(600);shot('Ffog')
    
    pg.evaluate("me.x=330;me.y=230");pg.wait_for_timeout(200);pg.click('#mn');pg.wait_for_timeout(300)
    pg.evaluate("$('sls').children[1].querySelector('button').click()");pg.wait_for_timeout(200);shot('Gmenu');pg.evaluate("$('cpy').click()");pg.wait_for_timeout(200);code=pg.evaluate("$('code').value");print('code',len(code))
    pg.evaluate("setLang('pl')");pg.evaluate("$('menu').scrollTop=500");pg.wait_for_timeout(200);shot('Hmenupl')
    pg.evaluate("localStorage.removeItem('krasny-1');F={step:0};K=[];$('code').value='KRxxx';$('cgo').click()");print('bad',pg.evaluate("$('cer').textContent"))
    pg.evaluate("c=>{$('code').value=c;$('cgo').click()}",code);pg.wait_for_timeout(900);print('restored',pg.evaluate('[F.step,K.length,place,me.x]'));shot('Ivillpl')
    pg.evaluate("void run(()=>T.marta())");pg.wait_for_timeout(1500);shot('Jpl');talk();pg.evaluate("setLang('en')");pg.evaluate("F.step=2;void run(()=>T.marta())");
    for _ in range(4):
        pg.wait_for_timeout(100);pg.evaluate("(fin(),dl.opts||$('opts').firstChild.click(),0)")
    pg.wait_for_timeout(100);pg.evaluate("fin()");pg.wait_for_timeout(150);shot('Ken');talk();pg.evaluate("void run(()=>note('Наковальня тёплая. Рядом ящик гвоздей. Очень много гвоздей.'))");pg.wait_for_timeout(1800);shot('Lnote')
    print(er);open('z/log.txt','w').write('\n'.join(log))
    n=len(S);X=Image.new('RGB',(8*300,((n+7)//8)*572),(90,90,200))
    for i,f in enumerate(S):X.paste(Image.open(f'z/{f}.png').convert('RGB').resize((293,556)),(i%8*300,i//8*572))
    X.save('ui.png')
