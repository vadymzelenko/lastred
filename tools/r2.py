from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');S=[];er=[]
    pg=b.new_context(viewport={'width':1100,'height':620},device_scale_factor=1.5,locale='ru-RU').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    def shot(n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    def beg(ch,F,place,x,y):pg.goto(U+f'glava{ch}.html');w(1000);ev("a=>void begin(a)",dict(v=3,ch=ch,F=F,K=['gray'],place=place,x=x,y=y));w(1400)
    pg.goto(U+'index.html');w(900);shot('i0')
    beg(1,dict(step=4),'village',330,250);shot('v1');ev("me.x=490;me.y=260");w(250);shot('v2')
    for c in('knight',):ev("c=>void show(c,'Проверка.')",c);w(400);shot('w'+c);w(1700);shot('w2'+c)
    ev("(hideD(),void run(()=>T.door()))");w(700)
    
    beg(2,dict(step=9),'village',150,200);shot('v4');beg(3,dict(step=4,c_in=1),'abbey',215,225);shot('ab');ev("void run(()=>T.down())");w(1500);ev("(ce.x=8,ce.y=4,ce.d=1,ce.a=Math.PI/2,ceBtn())");w(200);shot('d4');ev("(F.c_eho=1,ceBtn())");w(300);shot('d5');ev("(ce.x=6,ce.y=4,ceBtn())");w(200);shot('d6');ev("(F.c_door=1,ce.x=5,ce.y=3,ce.d=0,ce.a=0,ceBtn())");w(300);shot('d7')
    pg.goto(U+'index.html');w(900);pg.click('#go') if ev("!!document.getElementById('go')") else pg.locator('#gb button').first.click();w(3000);shot('p1')
    print(er);mont(S,'ui.png',h=440,cols=4)
