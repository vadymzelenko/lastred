from h1lib import *
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');S=[];er=[]
    pg=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5,locale='ru-RU').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    def beg(F,place,x,y):pg.goto(U+'glava6.html');w(900);ev("a=>void begin(a)",dict(v=3,ch=6,F=F,K=['gray'],place=place,x=x,y=y));w(1500)
    A=sys.argv[1]
    if A=='maps':
        beg(dict(step=7),'kray',140,200);shot('a1');ev("(me.x=330,me.y=230,F.step=9,F.g_sh=3)");w(300);shot('a2')
        beg(dict(step=9),'metel',450,700);shot('a3');ev("clock=6.7");w(400);shot('a4')
        ev("(me.x=460,me.y=410,clock=6.5)");w(400);shot('a5');ev("(me.x=180,me.y=250,clock=6.5)");w(400);shot('a6');ev("(me.x=740,me.y=540,clock=6.5)");w(400);shot('a7');ev("(me.x=690,me.y=170,clock=6.5)");w(400);shot('a8')
        beg(dict(step=10,g_tr=1,g_tz=4),'tropa',150,700);ev("(TR.reset(),key.ArrowUp=1)");w(1800);shot('b1');ev("(TR.stop=1,key.ArrowUp=0)");w(600);shot('b2')
        beg(dict(step=11),'tiho',170,240);shot('b3');ev("(F.step=13,F.g_fin=1)");w(300);shot('b4')
        for c in('lager','flagi','snegov','uhod','cvet','troe','mirk6','dar','stup','rost','shagi'):ev("c=>void show('','Проверка текста.',null,c)",c);w(500);shot('q_'+c)
        ev("void show('znam','Стой. Дальше метель.')");w(700);shot('q_zn')
    if A=='pz':
        beg(dict(step=9),'kray',90,232)
        for z in('znamya','shov','luch','palochki','verevka','sani'):
            ev("z=>void run(()=>puzzle(z))",z);w(1300);shot('p_'+z)
            if z=='shov':ev("PZ.api.S.p=[1,0,3,2,1,5]");ev("PZ.key({code:'x'})");w(300);shot('p_s2')
            if z=='znamya':ev("(PZ.api.S.o=[...Array(16).keys()],PZ.api.S.r=Array(16).fill(0))");ev("PZ.key({code:'x'})");w(300);shot('p_z2')
            if z=='verevka':ev("(PZ.api.S.p=[0,1,2,3,null,null,null],PZ.api.sel=5)");ev("PZ.key({code:'x'})");w(300);shot('p_v2')
            if z=='sani':ev("PZ.api.S.p=[[0,0],[2,0],[0,1],[3,1],[1,2]]");ev("PZ.key({code:'x'})");w(300);shot('p_sa2')
            if z=='luch':ev("PZ.api.S.s=[0,1,1,1,1,0,0,0,0,0]");ev("PZ.key({code:'x'})");w(300);shot('p_l2')
            ev("$('pzb').firstChild.click()");w(500)
    print(list(dict.fromkeys(er))[:6]);mont(S,'ui.png',h=440,cols=8)
