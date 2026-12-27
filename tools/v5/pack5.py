import json,io,base64,glob
from PIL import Image
P=json.load(open('n/pack.json'))
def strip(fs):
    r=b''.join(open(f,'rb').read() for f in fs);red=2 in r
    m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255,128])+bytes(253)))
    if not red:m=m.convert('1',dither=0)
    b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
N=['gorod','stol','lico','klyat','sneg','pole','tron','cher'];pics={}
for i,n in enumerate(N):
    f=sorted(glob.glob(f'm/{30+i}_*.raw'))
    if f:pics[n]=strip(f)
for k,n in zip(range(10,17),('dama','fonar','strazh','gosp','sonya','edrik','ilva')):pics[n]=strip(sorted(glob.glob(f'n/p{k}_*.raw')))
open('../game/art5.js','w').write('// ===== КАРТИНКИ ГЛАВЫ 5 =====\nwindow.ATLASES.push('+json.dumps([P['at'],P['spr']])+');\nwindow.BBSS=[window.BBS,'+json.dumps([P['bt'],P['bspr']])+'];\nObject.assign(window.PICS,'+json.dumps(pics)+');\n')
import os;print({k:v[0] for k,v in pics.items()},os.path.getsize('../game/art5.js')//1024)
