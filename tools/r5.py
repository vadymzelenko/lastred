from h1lib import *
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');S=[];er=[]
    pg=b.new_context(viewport={'width':640,'height':460},device_scale_factor=1.5,locale='ru-RU').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    def beg(F,place,x,y):pg.goto(U+'glava5.html');w(900);ev("a=>void begin(a)",dict(v=3,ch=5,F=F,K=['gray'],place=place,x=x,y=y));w(1500)
    A=sys.argv[1]
    if A=='maps':
        beg(dict(step=1),'vorota',200,190);shot('a1')
        beg(dict(step=2),'ulica',130,232);shot('a2');ev("(me.x=330,me.y=230)");w(300);shot('a3');ev("(me.x=500,me.y=230,F.step=3,F.c_pr=1,F.c_vyv=1)");w(300);shot('a4')
        beg(dict(step=3,c_pr=1),'ploshad',280,200);shot('a5');ev("(me.x=130,me.y=210)");w(300);shot('a6');ev("(me.x=420,me.y=290)");w(300);shot('a7');ev("(me.x=280,me.y=380,F.step=6)");w(300);shot('a8')
        beg(dict(step=4),'ploshad',280,180);ev("void run(()=>T.toDvor())");w(1500)
        for _ in range(4):ev("(fin?.(),$('opts').firstChild?.click())");w(200)
        shot('b1')
        for n,x,y,d,F in(('b2',2,10,3,''),('b3',4,8,0,''),('b4',6,8,1,''),('b5',2,8,3,''),('b6',4,8,0,'F.c_ten=1'),('b7',4,6,0,''),('b8',4,8,2,''),('b9',4,3,0,'(F.c_zer=1,F.c_lico=1)')):
            ev(f"({F or 0},ce.x={x},ce.y={y},ce.d={d},ce.a={d}*Math.PI/2,ceBtn())");w(250);shot(n)
    if A=='pz':
        beg(dict(step=3,c_t1=1),'ulica',90,232)
        for z in('stol','chasy','vyveski','ten','zerkalo','zam1','zam2','zam3','zam4'):
            ev("z=>void run(()=>puzzle(z))",z);w(1300);shot('p_'+z)
            if z=='ten':ev("(PZ.api.S.a=0,PZ.api.S.b=0)");w(300);shot('p_ten2')
            if z=='vyveski':ev("(PZ.api.S.p=[0,1,2,3,4])");ev("PZ.key({code:'x'})");w(300);shot('p_vy2')
            ev("$('pzb').firstChild.click()");w(500)
        for c in('klyat','lico','cher'):ev("c=>void show('','Проверка текста.',null,c)",c);w(900);shot('q_'+c)
    print(list(dict.fromkeys(er))[:6]);mont(S,'ui.png',h=330,cols=4)
