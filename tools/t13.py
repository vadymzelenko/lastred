from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    pg=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,locale='pl-PL').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    put=lambda s:ev("s=>localStorage.setItem('krasny-1',JSON.stringify(s))",s)
    pg.goto(U+'glava6.html');w(1200);pg.get_by_role('button',name='Zacznij').click() if pg.get_by_role('button',name='Zacznij').count() else ev("$('cb').children[0].click()");w(1500);print('с нуля',ev("[CH,place,F.step,F.c_var,K.length,$('txt').textContent]"))
    for pl,x,y,F in(('kray',150,280,dict(step=7)),('kray',150,280,dict(step=8)),('metel',300,350,dict(step=9,g_m1=1)),('metel',300,350,dict(step=9,g_m1=1,g_m2=1,g_m3=1)),('tropa',150,600,dict(step=10,g_tr=1,g_tz=2)),('tiho',170,240,dict(step=11)),('tiho',170,240,dict(step=12,g_mk=1)),('tiho',170,240,dict(step=13,end=1,g_fin=1)),('ploshad',280,300,dict(step=9)),('village',300,300,dict(step=9)),('ulica',150,236,dict(step=9)),('vorota',90,232,dict(step=9))):
        put(dict(v=3,ch=6,F=F,K=['gray'],place=pl,x=x,y=y,ts=1));pg.goto('about:blank');pg.goto(U+'glava6.html#c');w(1700);print(pl,ev("[place,F.step,busy,Math.round(me.x),Math.round(me.y),tr(T.goal()?.[0]||''),T.goal()[1],T.goal()[2],P().way?.(T.goal()[1])]"))
    ev("openMenu()");w(200);ev("($('ng').click(),$('ng').click())");w(1500);print('заново',ev("[place,F.step,$('txt').textContent]"))
    # карточка конца главы 5
    pg.goto('about:blank');pg.goto(U+'glava5.html');w(1000);ev("s=>localStorage.setItem('krasny-1',JSON.stringify(s))",dict(v=3,ch=5,F=dict(step=6,end=1,c_zov=2,c_var=2),K=['gray'],place='ploshad',x=280,y=182,ts=1));pg.goto('about:blank');pg.goto(U+'glava5.html');w(1300);pg.screenshot(path='z/n1.png');pg.get_by_role('button',name='Rozdział 6').click();w(3000);print(pg.url,ev("[CH,place,F.step,F.c_zov,F.end||0]"))
    pg.set_viewport_size({'width':844,'height':390});put(dict(v=3,ch=6,F=dict(step=9),K=['gray'],place='metel',x=300,y=350,ts=1));pg.goto('about:blank');pg.goto(U+'glava6.html#c');w(1700);ev("clock=6.6");w(300);pg.screenshot(path='z/n2.png');ev("void run(()=>puzzle('verevka'))");w(900);pg.screenshot(path='z/n3.png')
    pg.set_viewport_size({'width':390,'height':760});put(dict(v=3,ch=6,F=dict(step=12,g_mk=1),K=['gray'],place='tiho',x=170,y=194,ts=1));pg.goto('about:blank');pg.goto(U+'glava6.html#c');w(1700);pg.screenshot(path='z/n4.png')
    print(er[:4]);mont(['n1','n2','n3','n4'],'ui2.png',h=620,cols=4)
