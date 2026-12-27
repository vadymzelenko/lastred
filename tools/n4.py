from h1lib import *
L=Lab();g=L.page()
L.state(g,6,{'step':10,'g_tr':1},[],'tropa',150,600)
g.evaluate("(window.LOG=[],window._s=show,show=(w,t,o,p)=>{LOG.push(Math.round(performance.now())+' '+t.slice(0,30)+' y'+Math.round(me.y));return _s(w,t,o,p)},0)")
for i in range(6):
    g.keyboard.down('ArrowUp');g.wait_for_timeout(1200);g.keyboard.up('ArrowUp');g.keyboard.down('ArrowDown');g.wait_for_timeout(900);g.keyboard.up('ArrowDown');L.skip(g);g.wait_for_timeout(500)
print('\n'.join(g.evaluate('LOG')))
