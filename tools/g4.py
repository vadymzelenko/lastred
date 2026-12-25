from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((360,640),(390,740),(390,844),(412,915),(740,360)):
        c=b.new_context(viewport={'width':w,'height':h},locale='pl-PL');pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));r=[]
        for sv in(0,1):
            pg.goto('http://localhost:8123/index.html');pg.wait_for_timeout(300);r.append(pg.evaluate("document.getElementById('sub').scrollHeight-document.getElementById('sub').clientHeight"));pg.evaluate("localStorage.setItem('krasny-1','{\"F\":{\"step\":4},\"K\":[],\"place\":\"village\",\"x\":330,\"y\":250,\"v\":2}')")
        print(w,h,r,er)
    print('без перевода',pg.evaluate("STORY.flatMap(s=>s.text).filter(t=>typeof t=='string'&&tr(t)==t)"))
    pg.goto('file:///home/claude/k/posledniy-krasny/index.html');pg.wait_for_timeout(400);pg.click('#skip');pg.wait_for_timeout(1200);f=pg.frames[-1];print('file',f.url[-12:],f.evaluate("document.getElementById('cb').innerText"),er)
