import sys,re
from playwright.sync_api import sync_playwright
from PIL import Image
U='http://localhost:8123/'
def mont(S,n,h=560,cols=8):
    I=[Image.open(f'z/{f}.png').convert('RGB') for f in S];w=max(int(i.width*h/i.height) for i in I)+8;R=(len(I)+cols-1)//cols;M=Image.new('RGB',(w*min(cols,len(I)),(h+8)*R),(90,90,200))
    for k,i in enumerate(I):M.paste(i.resize((int(i.width*h/i.height),h)),(k%cols*w,k//cols*(h+8)))
    M.save(n)
# --- помощники для точечных проверок
class Lab:
    def __init__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome');s.S=[];s.err=[]
    def page(s,w=390,h=780,mob=True,lang='ru-RU'):
        g=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,locale=lang,has_touch=mob,is_mobile=mob).new_page();g.on('pageerror',lambda e:(s.err.append(1),print('ERR',str(e)[:300])));return g
    def state(s,g,ch,F,K,pl,x,y):
        g.goto(U+'lang.js');g.evaluate("a=>localStorage.setItem('krasny-1',JSON.stringify({v:3,ch:a[0],F:a[1],K:a[2],place:a[3],x:a[4],y:a[5],ts:Date.now()}))",[ch,F,K,pl,x,y]);s.open(g,ch)
    def open(s,g,ch):
        g.goto(U+f'glava{ch}.html#c');g.wait_for_timeout(1500)
        if g.locator('#card').is_visible():g.locator('#cb button').nth(0).click();g.wait_for_timeout(900)
    def shot(s,g,n):g.screenshot(path=f'z/{n}.png');s.S.append(n)
    def skip(s,g):g.evaluate("()=>{let n=0;return new Promise(r=>{const i=setInterval(()=>{if(dl){fin();$('opts').children[0]?.click();n=0}else if(++n>8&&(!busy||PZ||ce&&!ce.lock)){clearInterval(i);r(1)}},60)})}")
