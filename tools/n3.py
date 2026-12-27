from h1lib import *
L=Lab();pg_=L.page;st=L.state;sh=L.shot;S=L.S
D="()=>{let n=0;return new Promise(r=>{const i=setInterval(()=>{if(dl){fin();$('opts').children[0]?.click();n=0}else if(++n>8&&(!ce||!ce.lock||PZ)){clearInterval(i);r(1)}},60)})}"
FL="{step:5,c_in:1,"+",".join(f"c_{x}:1" for x in'teplo,zapah3,mera,eho,izraz,chern'.split(','))+"}"
def enter(g,F):
    st(g,3,F,[],'abbey',215,200);g.evaluate("(run(()=>T.down()),0)");g.wait_for_timeout(1700);g.evaluate(D)
    g.evaluate("(ce.x=5,ce.y=4,ce.d=0,ce.a=0,ceBtn(),0)");g.wait_for_timeout(150)
for how in('leave','esc','reload','plain','old'):
    g=pg_(390,780,True);F=g.evaluate("()=>("+FL+")") if 0 else {k:1 for k in['c_in']+['c_'+x for x in'teplo,zapah3,mera,eho,izraz,chern'.split(',')]};F['step']=5
    enter(g,F)
    if how=='old':g.evaluate("(localStorage.setItem('krasny-z',JSON.stringify({horovod:{o:[4,0,1,5,3,2]}})),0)")
    g.click('#ca');g.wait_for_timeout(300);g.evaluate(D);g.wait_for_timeout(300)
    g.evaluate("(PZ.api.S.o=[0,4,1,5,3,2],0)")
    def tap(i):
        q=g.evaluate("i=>{const b=$('pzc').getBoundingClientRect(),p=ZG.horovod.pos(i);return[b.left+p[0]/150*b.width,b.top+p[1]/150*b.height]}",i);g.mouse.click(*q);g.wait_for_timeout(80)
    tap(0);tap(1);print(how,'z',g.evaluate("[PZ?.api.S.o+'',localStorage.getItem('krasny-z2')]"),end=' ')
    if how=='leave':g.click('#pzb button >> nth=0')
    if how=='esc':g.keyboard.press('Escape')
    if how=='reload':
        g.wait_for_timeout(2300);print('F',g.evaluate("JSON.parse(localStorage.getItem('krasny-1')).F.c_door"),end=' ');g.goto(U+'glava3.html#c');g.wait_for_timeout(1500)
        if g.locator('#card').is_visible():g.locator('#cb button',has_text='Продолжить').first.click();g.wait_for_timeout(900)
        g.evaluate("(run(()=>T.down()),0)");g.wait_for_timeout(1700);g.evaluate(D);g.evaluate("(ce.x=5,ce.y=4,ce.d=0,ce.a=0,ceBtn(),0)")
    else:g.wait_for_timeout(2300);g.evaluate(D);g.wait_for_timeout(2200);g.evaluate(D)
    print('door',g.evaluate("[F.c_door,ce.lock,$('ca').textContent,$('ca').hidden]"),end=' ');
    if how=='plain':sh(g,'d1')
    if how in('leave','plain'):g.click('#ca')
    else:g.click('#cu')
    g.wait_for_timeout(700);print('pos',g.evaluate("[ce.x,ce.y,ce.lock]"));
    if how=='plain':sh(g,'d2');mont(S,'ui.png')
