from h1lib import *
L=Lab();g=L.page()
def play(g,f,shots,stop=400):
    g.evaluate(f"(run({f}),0)");seen=set()
    for _ in range(stop):
        g.wait_for_timeout(130)
        t=g.evaluate("$('dlg').hidden?null:dl?.text");
        if not t:
            if g.evaluate("!busy"):return
            continue
        for k,n in shots.items():
            if k in t and k not in seen:
                seen.add(k);g.evaluate("fin()");g.wait_for_timeout(200 if n!='p1' else 100);L.shot(g,n)
                if n=='p1':g.wait_for_timeout(2600);L.shot(g,'p2')
        g.evaluate("(fin(),$('opts').children[0]?.click())")
L.state(g,6,{'step':9,'g_m1':1,'g_m2':1,'g_m3':1},[],'metel',450,400)
play(g,"T.vosmoy",{'Ты бьёшь':'u1','Это был барабан':'u2'})
L.state(g,6,{'step':11,'g_m1':1,'g_say':2},[],'tiho',122,200)
play(g,"T.sych",{'Вы стоите':'q1','Они оба':'q0','встаёт Сыч':'q2','улыбнуться':'p1','Отец?':'q3','Последний красный':'q4'})
g.evaluate("(me.x=140,me.y=205,0)");g.wait_for_timeout(600);L.shot(g,'t1')
play(g,"()=>T.cvetok()",{'Что с ним будет':'q5'},120) if 0 else None
g2=L.page();g2.goto(U+'lang.js');L.state(g2,5,{'step':0,'oak':1,'c_x':1},[],'village',158,206)
play(g2,"T.siena",{'Соседка':'m0','до полудня':'m1','Это хворь':'m2'})
g3=L.page(1200,640,False);L.state(g3,6,{'step':12,'g_pep':1},[],'tiho',140,205);L.shot(g3,'w1')
mont([x for x in L.S if x!='w1'],'ui.png',h=520,cols=8);mont(['w1'],'ui2.png',h=500)
print(L.err,L.S)
