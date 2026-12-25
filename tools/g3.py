from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=[]
    def new(w,h,d=2,touch=False,lang='ru-RU'):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=touch,is_mobile=touch,locale=lang);pg=c.new_page();pg.er=[];pg.on('pageerror',lambda e:pg.er.append(str(e)));return pg
    U='http://localhost:8123/'
    def boot(pg,st="F={step:3,touch:3,dog:1};K=['gray','jars'];place='village';me.x=330;me.y=250;put(KEY,pack())"):
        pg.goto(U+'glava1.html');pg.wait_for_timeout(700);pg.evaluate(st);pg.goto('about:blank');pg.goto(U+'glava1.html#c');pg.wait_for_timeout(1400)
    def shot(pg,n):pg.screenshot(path=f'z/{n}.png');S.append(n)
    pg=new(390,844,3,True);boot(pg)
    pg.evaluate("window.LOGM=[];{const o=render;render=()=>{o();LOGM.push([performance.now(),DX,DY,Math.round(me.x*px)-DX,Math.round(me.y*px)-DY,me.d])}}")
    k=pg.eval_on_selector('#pad','e=>{const b=e.getBoundingClientRect();return[b.left+b.width/2,b.top+b.height/2,b.width/2]}')
    pg.mouse.move(k[0],k[1]);pg.mouse.down();pg.mouse.move(k[0]+k[2]*.62,k[1]+k[2]*.60,steps=3);pg.wait_for_timeout(1100);shot(pg,'a1');pg.mouse.up();pg.wait_for_timeout(300)
    L=pg.evaluate('LOGM.slice(12,60)');print('px',pg.evaluate('px'),'экран рыцаря',sorted({(round(l[3]),round(l[4])) for l in L}),'взгляд',{l[5] for l in L})
    print('шаги мира',[(L[i+1][1]-L[i][1],L[i+1][2]-L[i][2]) for i in range(0,24)])
    pg.evaluate("void run(()=>go('hut',73,190))");pg.wait_for_timeout(1200);pg.evaluate("me.y=170");pg.wait_for_timeout(200);shot(pg,'a2');print('err',pg.er)
    pg=new(360,640,2,True,'pl-PL');boot(pg,"F={step:1,touch:0};K=['gray'];place='hut';me.x=60;me.y=128;put(KEY,pack())");shot(pg,'b1');pg.evaluate("F.step=4;void run(()=>T.hob())");
    for _ in range(4):pg.wait_for_timeout(80);pg.evaluate("(fin(),dl.opts||$('opts').firstChild.click(),0)")
    pg.wait_for_timeout(100);pg.evaluate("fin()");pg.wait_for_timeout(100);shot(pg,'b2');shot(pg,'b2');S.pop();print('lang',pg.evaluate('LANG'),pg.er)
    pg.evaluate("localStorage.setItem('krasny-1',JSON.stringify({F:{step:9,touch:3},K:['gray'],place:'hut',x:93,y:154}))");pg.goto(U+'index.html');pg.wait_for_timeout(900);shot(pg,'b3');pg.click('#cont');pg.wait_for_timeout(1700);shot(pg,'b4');print('старое сохранение',pg.frames[-1].evaluate('[place,me.x,me.y,F.step,hits(me.x,me.y)]'),pg.er)
    pg=new(390,844,2,True,'en-GB');pg.goto(U+'index.html');pg.wait_for_timeout(700);shot(pg,'c1');pg.click('#start');pg.wait_for_timeout(5200);shot(pg,'c2')
    pg=new(844,390,2,True);boot(pg);shot(pg,'l1');pg.evaluate("void run(()=>go('hut',73,170))");pg.wait_for_timeout(1200);shot(pg,'l2');pg.evaluate("F.step=4;void run(()=>T.hob())");pg.wait_for_timeout(1500);shot(pg,'l3');pg.goto(U+'index.html');pg.wait_for_timeout(700);shot(pg,'l4');print(pg.er)
    pg=new(1280,760,1);boot(pg);pg.evaluate("me.x=350;me.y=236");pg.wait_for_timeout(200);shot(pg,'d1');pg.evaluate("void run(()=>go('hut',73,170))");pg.wait_for_timeout(1300);shot(pg,'d2');pg.goto(U+'glava1.html');pg.wait_for_timeout(800);shot(pg,'d3');print(pg.er)
    X=Image.new('RGB',(8*300,1400),(90,90,200));x=0
    for f in S[:8]:
        im=Image.open(f'z/{f}.png').convert('RGB');im=im.resize((290,int(290*im.height/im.width)));X.paste(im,(x,0));x+=300
    for i,f in enumerate(S[8:]):
        im=Image.open(f'z/{f}.png').convert('RGB');im=im.resize((590,int(590*im.height/im.width)));X.paste(im,(i%4*600,650+i//4*300 if i<4 else 960))
    X.save('ui.png')
