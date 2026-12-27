from h1lib import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    pg=b.new_context(viewport={'width':390,'height':760},locale='ru-RU').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));ev=pg.evaluate;w=pg.wait_for_timeout
    for how in('road','menu','card'):
        pg.goto(U+'glava4.html');w(900)
        ev("s=>localStorage.setItem('krasny-1',JSON.stringify(s))",dict(v=3,ch=4,F=dict(step=8,end=1,c_imya=1,c_yan=1,c_vk=1,c_sk=1),K=['gray','odin'],place='village',x=600,y=290,ts=1))
        pg.goto('about:blank');pg.goto(U+'glava4.html'+('' if how=='card' else '#c'));w(1800)
        if how=='road':
            ev("fin?.()");ev("void run(T.dalshe)");w(700);ev("fin?.()");w(200);print(ev("[$('txt').textContent,$('opts').innerText,busy]"));ev("$('opts').children[0].click()")
        elif how=='menu':ev("openMenu()");w(200);pg.screenshot(path='z/m.png');ev("$('nx').click()")
        else:pg.get_by_role('button',name='Глава 5. Столица').click()
        w(3500);print(how,pg.url,ev("[CH,place,F.step,F.imya,F.yan,F.vk,F.end||0,K.length]"),ev("$('txt').textContent"))
    print(er)
