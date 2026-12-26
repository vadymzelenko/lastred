from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=[]
    for side,seq in(('A','back,back,hold'),('B','release,hold')):
        pg=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='ru-RU',has_touch=True,is_mobile=True).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        ev=pg.evaluate;w=pg.wait_for_timeout
        def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
        pg.goto(U+'glava2.html');w(900);ev("void begin({v:3,ch:2,F:{step:5,in:1,fig:1,gears:1,promise:1},K:['gray','glove','poppy'],place:'yard',x:214,y:216})");w(700);ev("void run(()=>T.mdoor())");w(1400)
        ev("s=>{ce.x=s=='A'?2:8;ce.y=3;ce.d=s=='A'?3:1;ce.a=ce.d*Math.PI/2;ceBtn()}",side);w(200);shot(side+'0');pg.click('#ca')
        def st():return ev("[dl?.text||'',dl?.opts,ce?.d,ce?.lock,F.lever||0]")
        log=[]
        def nxt(lim=60):
            for _ in range(lim):
                w(150)
                if ev("!!dl||!ce.lock"):break
            ev("dl&&fin()");w(80);t=st();log.append(t[0][:60]);return t
        for a in seq.split(','):
            while True:
                t=nxt()
                if not t[0]:
                    if not ev("F.lever"):pg.click('#ca');continue
                    break
                if not t[1]:pg.click('#opts button');continue
                if 'Одному' in t[0]:
                    pg.click('#opts button:nth-child(%d)'%(2 if a=='release' else 1))
                    if a=='release':
                        t=nxt();shot(side+'r');pg.click('#opts button');break
                    continue
                shot(side+a);pg.click('#opts button:nth-child(%d)'%(2 if a=='back' else 1))
                if a=='back':
                    w(900);nxt();shot(side+'b2');pg.click('#opts button');break
        for _ in range(12):
            t=nxt(20)
            if t[0]:
                if 'поднялась' in t[0]:shot(side+'z')
                pg.click('#opts button')
            elif not t[3]:break
        w(300);shot(side+'e');print(side,st(),er);print('\n'.join('   '+l for l in log if l))
        # ко второму рычагу, потом наверх, перезагрузка посередине
        ev("(ce.x=5,ce.y=3,ce.d=0,ce.a=0,ceBtn())");w(200);shot(side+'g');pg.keyboard.press('ArrowUp');w(500);print('у лестницы',ev("[ce.x,ce.y,$('ca').hidden,$('ceg').textContent]"));shot(side+'u')
        pg.reload();w(900);pg.click('#cb button') if ev("!$('card').hidden") else None;w(900);print('после перезагрузки',ev("[place,F.step,F.lever,F.gears]"));ev("void run(()=>T.mdoor())");w(1400);ev("(ce.x=5,ce.y=3,ce.d=0,ce.a=0,ceBtn())");w(150);print('решётка открыта:',ev("ce.D.look('U','')!=null"),er)
    mont(S,'ui.png',h=560,cols=8)
