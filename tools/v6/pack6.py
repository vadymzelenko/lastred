import json,io,base64,glob,os
from PIL import Image
P=json.load(open('n/pack.json'))
def strip(fs):
    r=b''.join(open(f,'rb').read() for f in fs);red=2 in r
    m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255,128])+bytes(253)))
    if not red:m=m.convert('1',dither=0)
    b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
N=['lager','flagi','snegov','uhod','cvet','troe','mirk6','dar','stup','rost','shagi'];pics={}
for i,n in enumerate(N):pics[n]=strip(sorted(glob.glob(f'm/{40+i}_*.raw')))
pics['znam']=strip(sorted(glob.glob('n/p17_*.raw')))
open('../game/art6.js','w').write('// ===== КАРТИНКИ ГЛАВЫ 6 =====\nwindow.ATLASES.push('+json.dumps([P['at'],P['spr']])+');\nObject.assign(window.PICS,'+json.dumps(pics)+');\n')
print({k:v[0] for k,v in pics.items()},os.path.getsize('../game/art6.js')//1024)
