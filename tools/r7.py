from h1lib import *
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    pg=b.new_context(viewport={'width':390,'height':700},device_scale_factor=1,locale='ru-RU').new_page();pg.on('pageerror',lambda e:er.append(str(e)[:300]));w=pg.wait_for_timeout
    for f in sys.argv[1]:
        S=[];pg.goto(U+f'final.html?f={f}');w(1200)
        if f=='1':pg.screenshot(path='z/s0.png');S.append('s0')
        pg.click('#start');w(300)
        T=pg.evaluate("STORIES[%s].map(s=>s.len)"%f);a=0
        for i,L in enumerate(T):
            c=pg.evaluate("([f,i])=>(STORIES[f][i].c||[]).length",[f,i])
            for q in ((.4,.93) if c else (.55,)) if L>8 else (.9,):
                pg.evaluate("t=>{const k=document.getElementById('seek'),b=k.getBoundingClientRect(),e=(n,x)=>k.dispatchEvent(new PointerEvent(n,{clientX:x,clientY:b.top+5,pointerId:1,bubbles:true}));k.setPointerCapture=()=>{};e('pointerdown',b.left+b.width*t/300);e('pointerup',0)}",a+L*q);w(1500)
                n=f'f{f}_{i}_{int(q*100)}';pg.screenshot(path=f'z/{n}.png');S.append(n)
            a+=L
        mont(S,f'uf{f}.png',h=470,cols=8)
    print(er[:5])
