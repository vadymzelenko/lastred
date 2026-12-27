from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,locale='pl-PL');pg=c.new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.on('requestfailed',lambda q:er.append('нет '+q.url) if '8123' in q.url else 0);w=pg.wait_for_timeout
    pg.goto(U);w(1000);pg.screenshot(path='z/n1.png')
    pg.evaluate("s=>localStorage.setItem('krasny-1',JSON.stringify(s))",dict(v=3,ch=6,F=dict(step=12,g_mk=1),K=['gray','mirk'],place='tiho',x=170,y=194,ts=1));pg.reload();w(1200);pg.screenshot(path='z/n2.png')
    pg.click('#cont');w(2500);f=pg.frames[1];print(f.url)
    f.evaluate("void run(T.vybor)");w(600)
    for _ in range(60):
        w(120)
        if f.evaluate("F.end||0"):break
        if f.evaluate("$('dlg').hidden"):continue
        k=1 if f.evaluate("(fin(),dl?.opts?.length||0)")==4 else 0;f.evaluate("k=>$('opts').children[k]?.click()",k)
    w(1800);pg.screenshot(path='z/n3.png');f.get_by_role('button',name='Obejrzyj finał').click();w(2500);f=pg.frames[1];print(f.url);pg.screenshot(path='z/n4.png')
    f.click('#start');w(9000);print('идёт',f.evaluate("[document.getElementById('clock').textContent,document.getElementById('line').textContent]"));pg.screenshot(path='z/n5.png')
    # все строки переведены
    print('без перевода',[x for l in('pl','en') for x in f.evaluate("l=>{window.LANG=l;const o=[];for(const k in STORIES)for(const s of STORIES[k])for(const t of s.text)if(/[а-яё]/i.test(tr(t)))o.push(t);window.LANG='pl';return o}",l)][:5])
    f.evaluate("(()=>{const k=document.getElementById('seek'),b=k.getBoundingClientRect();k.setPointerCapture=()=>{};k.dispatchEvent(new PointerEvent('pointerdown',{clientX:b.left+b.width*.985,clientY:b.top+4,pointerId:1}));k.dispatchEvent(new PointerEvent('pointerup',{pointerId:1}))})()");w(7500);pg.screenshot(path='z/n6.png')
    f.locator('#fin .bk').click();w(3000);f=pg.frames[1];print(f.url,f.evaluate("[CH,place,F.step,F.g_fin||0,F.end||0]"));pg.screenshot(path='z/n7.png')
    # заставка пройденной главы 6 и возврат к началу
    pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('krasny-1'));s.F.step=13;s.F.end=1;s.F.g_fin=3;localStorage.setItem('krasny-1',JSON.stringify(s))}")
    pg.goto(U+'glava6.html');w(1500);pg.get_by_role('button',name='Obejrzyj finał').click();w(2500);print(pg.url,pg.evaluate("document.getElementById('cv').width"));
    pg.set_viewport_size({'width':844,'height':390});w(500);pg.screenshot(path='z/n8.png')
    print(er[:6]);mont(['n1','n2','n3','n4','n5','n6','n7'],'ui2.png',h=640,cols=7)
