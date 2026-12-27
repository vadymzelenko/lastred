from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    pg=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,locale='pl-PL').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    put=lambda s:ev("s=>localStorage.setItem('krasny-1',JSON.stringify(s))",s)
    pg.goto(U+'glava4.html');w(1200)
    put(dict(v=3,ch=4,F=dict(step=8,end=1,c_imya=1,c_yan=1,c_vk=1),K=['gray','odin'],place='doroga',x=150,y=500,ts=1));pg.goto(U+'glava4.html');w(1500);pg.screenshot(path='z/n1.png')
    pg.goto('about:blank');pg.goto(U+'glava4.html#c');w(1800);ev("openMenu()");w(300);pg.screenshot(path='z/n2.png');ev("$('mx').click()");w(200)
    ev("void run(T.dalshe)");w(900);ev("fin?.()");w(300);print(ev("[$('txt').textContent,$('opts').innerText]"));ev("$('opts').children[0].click()");w(3500)
    print(pg.url,ev("[CH,place,F.step,F.imya,F.yan,F.vk,F.end,K.length]"),ev("$('txt').textContent"))
    for pl,x,y,F in(('village',500,262,dict(step=1)),('vorota',90,232,dict(step=1)),('ulica',150,236,dict(step=2,c_da=1)),('ploshad',150,320,dict(step=3,c_t1=1)),('ploshad',150,320,dict(step=4,c_t1=1,c_t2=1,c_t3=1)),('ploshad',150,320,dict(step=6,end=1))):
        put(dict(v=3,ch=5,F=F,K=['gray'],place=pl,x=x,y=y,ts=1));pg.goto('about:blank');pg.goto(U+'glava5.html#c');w(1900);print(pl,ev("[place,F.step,busy,Math.round(me.x),Math.round(me.y),tr(T.goal()?.[0]||''),desc(clean(JSON.parse(localStorage.getItem(KEY))))]"))
    # дворец: сохранение посреди и возвращение
    for F in(dict(step=4),dict(step=4,c_ten=1),dict(step=4,c_ten=1,c_zer=1,c_lico=1),dict(step=5,c_ten=1,c_zer=1,c_lico=1,c_z0=1,c_z1=1,c_z2=1,c_z3=1,c_dv=1)):
        put(dict(v=3,ch=5,F=F,K=['gray'],place='ploshad',x=280,y=182,ts=1));pg.goto('about:blank');pg.goto(U+'glava5.html#c');w(1800);ev("void run(T.toDvor)");w(1600);ev("fin?.()");w(200);print('дворец',ev("[!!ce,ce?.x,ce?.y,$('txt').textContent.slice(0,50),$('goal')?.textContent]"))
    ev("void puzzle?.('chasy')") if ev("typeof puzzle=='function'") else 0;w(500);pg.screenshot(path='z/n3.png')
    for n in(1,2,3):
        pg.goto(U+f'glava{n}.html');w(1300);print(n,ev("[CH,NEXT,$('card').hidden]"))
    pg.screenshot(path='z/n4.png')
    print(er[:4]);mont(['n1','n2','n3','n4'],'ui2.png',h=620,cols=4)
