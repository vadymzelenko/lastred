import io,base64,glob,json
from PIL import Image
def strip(fs):
    r=b''.join(open(f,'rb').read() for f in fs);m=Image.frombytes('L',(128,128*len(fs)),r.translate(bytes([0,255,128])+bytes(253))).convert('1',dither=0);b=io.BytesIO();m.save(b,'PNG',optimize=True);return [len(fs),base64.b64encode(b.getvalue()).decode()]
P={n:strip(sorted(glob.glob(f'm/{k}_*.raw'))) for n,k in [('put',70),('udar',71),('pepel',72),('mogila',73)]}
P['stoit']=strip(sorted(glob.glob('m/72_*.raw'))[:8])
for f,c,L in [('art8.js','ДОРОГА МЕЖДУ МЕСТАМИ (общая для всех глав)',['put']),('art9.js','ПОВОРОТЫ СЮЖЕТА, главы 5 и 6',['udar','stoit','pepel','mogila'])]:
    open('../game/'+f,'w').write('// ===== '+c+' =====\nwindow.PICS=window.PICS||{};Object.assign(window.PICS,'+json.dumps({k:P[k] for k in L})+');\n')
