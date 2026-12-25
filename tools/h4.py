from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=[]
    def new(w,h,d=2,l='ru-RU',t=True):
        pg=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,locale=l,has_touch=t,is_mobile=t).new_page();pg.er=[];pg.on('pageerror',lambda e:pg.er.append(str(e)[:300]));return pg
    def shot(pg,n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    SV="{v:3,ch:1,F:{step:10,touch:3,dog:1,two:1,promise:2,sky:1,hob:0,grass:0,tim:1},K:['gray','glove','cellar','poppy','flower','sky','two'],place:'village',x:330,y:40}"
    pg=new(390,844);pg.goto(U+'glava1.html');pg.wait_for_timeout(700);pg.evaluate("void begin("+SV+")");pg.wait_for_timeout(700)
    pg.evaluate("me.y=30")
    for _ in range(12):pg.wait_for_timeout(250);pg.evaluate("(()=>{if(dl){fin();$('opts').firstChild.click()}})()")
    pg.wait_for_timeout(900);shot(pg,'k1');pg.evaluate("put('krasny-s1',pack())");pg.click('#cb button');pg.wait_for_timeout(2600);print('->',pg.url[-14:],pg.evaluate("[CH,F.step,F.two,F.promise,F.dog,K.length,place]"));shot(pg,'k2')
    for _ in range(14):pg.wait_for_timeout(150);pg.evaluate("(()=>{if(dl){fin();$('opts').firstChild.click()}})()")
    pg.wait_for_timeout(400);pg.click('#mn');pg.wait_for_timeout(300);shot(pg,'k3');pg.click('#sls .sl:nth-child(2) button:nth-child(2)');pg.wait_for_timeout(2200);print('загрузка главы 1 ->',pg.url[-14:],pg.evaluate("[CH,F.step,place]"))
    pg.goto(U+'index.html');pg.wait_for_timeout(700);shot(pg,'k4');pg.click('#skip2');pg.wait_for_timeout(1500);print('iframe',pg.frames[-1].url[-12:],pg.er)
    pg.reload();pg.wait_for_timeout(600);pg.click('#cont');pg.wait_for_timeout(1800);print('продолжить',pg.frames[-1].url[-14:])
    for w,h,l in((844,390,'en-GB'),(1280,760,'ru-RU')):
        t=w<1000;pg=new(w,h,2 if t else 1,l,t);pg.goto(U+'glava2.html');pg.wait_for_timeout(900);n='L' if t else 'D'
        pg.evaluate("void begin({v:3,ch:2,F:{step:3,prints:1,post:3,promise:1},K:['gray','glove','poppy'],place:'yard',x:214,y:216})");pg.wait_for_timeout(900);shot(pg,n+'1')
        pg.evaluate("void run(()=>T.yard1())");pg.wait_for_timeout(1500);shot(pg,n+'2');pg.evaluate("(fin(),$('opts').firstChild.click(),fin(),0)");pg.wait_for_timeout(300);pg.evaluate("if(dl){fin();$('opts').firstChild.click()}");pg.wait_for_timeout(500)
        pg.evaluate("F.step=5;F.in=1;F.fig=0;void run(()=>T.floor1())");pg.wait_for_timeout(1500);pg.evaluate("ce.x=5;ce.y=6;ce.d=0;ce.a=0;ceBtn()");pg.wait_for_timeout(200);shot(pg,n+'3')
        pg.evaluate("ce.x=3;ce.y=3;ceBtn()");pg.wait_for_timeout(200);pg.click('#ca');pg.wait_for_timeout(200);pg.evaluate("(fin(),$('opts').firstChild.click())");pg.wait_for_timeout(500);shot(pg,n+'4')
        pg.evaluate("PZ.key({code:'Escape'})");pg.wait_for_timeout(300);pg.evaluate("mg=3;void ce.q(()=>ask('roman','Двести десять. Подвинься, свет загородил.',['Назвать имя','Остановить камень рукой','Спросить ещё']))");pg.wait_for_timeout(300);pg.evaluate("fin()");pg.wait_for_timeout(200);shot(pg,n+'5');print(pg.er)
    I=[Image.open(f'z/{f}.png').convert('RGB') for f in S];M=Image.new('RGB',(2400,1500),(90,90,200));x=0
    for i in I[:4]:M.paste(i.resize((290,628)),(x,0));x+=298
    for k,i in enumerate(I[4:]):M.paste(i.resize((474,int(474*i.height/i.width))),(k%5*480,640+k//5*300))
    M.save('ui.png')
