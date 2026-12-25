import json,io,base64,glob
from PIL import Image
P=json.load(open('n/pack.json'))
def strip(fs):
    r=b''.join(open(f,'rb').read() for f in fs);red=2 in r
    m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255,128])+bytes(253)))
    m=m.convert('1',dither=0) if not red else m
    b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
N=['mill','stone','petal','bread','pair','night','hand','shade']
pics={n:strip(sorted(glob.glob(f'm/{i}_*.raw'))) for i,n in enumerate(N)};pics['roman']=strip([f'n/r_{f:02d}.raw' for f in range(12)])
open('../game/art2.js','w').write('// ===== КАРТИНКИ ГЛАВЫ 2 =====\nwindow.ATLASES='+json.dumps([[P['at'],P['spr']]])+';\nwindow.BBS='+json.dumps([P['bt'],P['bspr']])+';\nwindow.PICS='+json.dumps(pics)+';\nwindow.ONCE={shade:12};\n')
import os;print({k:len(v[1])//1024 for k,v in pics.items()},os.path.getsize('../game/art2.js')//1024)
S=Image.new('RGB',(1320,330),(90,90,200))
for i,(s,f) in enumerate([(7,8),(7,20),(7,30),(1,12)]):
    im=Image.new('RGB',(128,128));im.putdata([((40,38,35),(250,250,250),(214,36,40))[c] for c in open(f'm/{s}_{f:03d}.raw','rb').read()]);S.paste(im.resize((320,320),0),(4+i*328,4))
S.save('n/sc.png')
