from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);S=[]
    for tag,url in(('h','http://localhost:8123/index.html'),('f','file:///home/claude/k/game/index.html')):
        pg=b.new_page(viewport={'width':390,'height':740},device_scale_factor=2);er=[];pg.on('pageerror',lambda e:er.append(str(e)))
        pg.goto(url);pg.wait_for_timeout(1300);pg.screenshot(path=f'z/{tag}0.png');pg.click('#start');pg.wait_for_timeout(800)
        k=pg.eval_on_selector('#seek','e=>{const b=e.getBoundingClientRect();return[b.left,b.top+20,b.width]}')
        pg.mouse.click(k[0]+k[2]*.085,k[1]);pg.wait_for_timeout(2600);pg.screenshot(path=f'z/{tag}1.png');pg.mouse.click(k[0]+k[2]*.988,k[1]);pg.wait_for_timeout(4200);pg.screenshot(path=f'z/{tag}2.png')
        pg.click('#fin .ch');pg.wait_for_timeout(1500);fr=pg.frames[-1];fr.click('#cb button');pg.wait_for_timeout(2500);pg.screenshot(path=f'z/{tag}3.png');print(tag,fr.url[-12:],fr.evaluate('F.step+" "+!!AC'),er);S+=[f'{tag}{i}' for i in range(4)]
        if tag=='f':
            for _ in range(60):
                if fr.evaluate('!busy'):break
                fr.evaluate("(fin(),dl&&$('opts').firstChild.click(),0)");pg.wait_for_timeout(50)
            pg.wait_for_timeout(600);fr.evaluate("me.x=122;me.y=84");pg.wait_for_timeout(500);pg.screenshot(path='z/f4.png');S.append('f4');a=fr.evaluate('[me.x,me.y]');pg.mouse.move(150,500);pg.mouse.down();pg.mouse.move(110,540,steps=4);pg.wait_for_timeout(600);pg.mouse.up();print('joy',a,fr.evaluate('[me.x,me.y]'))
            fr.evaluate("F.step=7;me.d=0;void run(()=>cellar())");pg.wait_for_timeout(1300);fr.evaluate("void ce.step()");pg.wait_for_timeout(500);fr.evaluate("ce.x=3;ce.y=1;ce.d=2;ce.a=Math.PI;");pg.wait_for_timeout(300);pg.screenshot(path='z/f5.png');S.append('f5')
    pg=b.new_page(viewport={'width':1200,'height':700});pg.goto('http://localhost:8123/glava1.html');pg.wait_for_timeout(1000);pg.click('#cb button');pg.wait_for_timeout(2600);pg.screenshot(path='z/w1.png')
    pg.evaluate("(fin(),dl.res=()=>{},hideD(),dl=null,F.step=3,busy=false,void run(()=>go('village',330,260)))");pg.wait_for_timeout(1500);pg.screenshot(path='z/w2.png')
    X=Image.new('RGB',(10*240,456+420),(90,90,200))
    for i,f in enumerate(S):X.paste(Image.open(f'z/{f}.png').convert('RGB').resize((234,444)),(i*240,0))
    for i in(1,2):X.paste(Image.open(f'z/w{i}.png').convert('RGB').resize((720,420)),((i-1)*730,456))
    X.save('ui.png')
