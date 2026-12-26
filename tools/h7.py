from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=[];er=[]
    for nm,vw,vh,lg,mob in(('L',844,390,'en-US',1),('D',1280,760,'ru-RU',0),('S',360,640,'en-US',1)):
        c=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=1.5,locale=lg,has_touch=bool(mob),is_mobile=bool(mob));pg=c.new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        ev=pg.evaluate;w=pg.wait_for_timeout
        def shot(n):pg.screenshot(path=f'z/{nm}{n}.png');S.append(nm+n)
        pg.goto(U+'index.html');w(900);shot('i')
        pg.goto(U+'glava3.html');w(1300);ev("void begin({v:3,ch:3,F:{step:3,c_can:3},K:[],place:'abbey',x:215,y:225})");w(900);shot('a')
        for k in ['kolokol','eho','izraz','chern','horovod']:
            ev("k=>void run(()=>puzzle(k))",k);w(600);shot(k);pg.click('#pzb button');w(200)
        ev("(F.step=4,F.c_in=1,0)");ev("void run(()=>T.down())");w(1500);ev("(ce.x=8,ce.y=4,ce.d=1,ce.a=Math.PI/2,ceBtn())");w(200);shot('d')
        ev("void show('krasil',VAT[5].t,null,'girl')");w(2500);shot('g');ev("void show('sych','Он смотрит на твои сапоги. На них засохла краска.',['Сказать правду','Промолчать'],'izba')");w(2500);shot('z')
        if nm=='D':
            pg.goto(U+'glava2.html');w(1200);ev("void begin({v:3,ch:2,F:{step:9,stop:1,skyQ:1,norma:1},K:['gray','names'],place:'village',x:150,y:200})");w(700);ev("void run(()=>T.window())");w(500)
            for _ in range(8):ev("dl&&(fin(),$('opts').firstChild.click())");w(500)
            w(900);shot('e2');pg.click('#cb button');w(2500);print('переход',pg.url,ev("[CH,F.step,F.stop,F.skyQ,K.length,place]"))
    print(er)
    for n in('L','D','S'):mont([s for s in S if s[0]==n],f'ui_{n}.png',h=300 if n!='S' else 520,cols=4 if n!='S' else 11)
