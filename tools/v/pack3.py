exec(open('pack2.py').read().split("N=['mill'")[0].replace("n/pack.json","n3/pack.json"))
N=['abbey','bell','vats','girl','lesson','dno','izba','hands']
pics={n:strip(sorted(glob.glob(f'm/{i+10}_*.raw'))) for i,n in enumerate(N)};pics['monk']=strip([f'n3/r_{f:02d}.raw' for f in range(12)])
open('../game/art3.js','w').write('// ===== КАРТИНКИ ГЛАВЫ 3 =====\nwindow.ATLASES.push('+json.dumps([P['at'],P['spr']])+');\nwindow.BBSS=[window.BBS,'+json.dumps([P['bt'],P['bspr']])+'];\nObject.assign(window.PICS,'+json.dumps(pics)+');\n')
import os;print({k:len(v[1])//1024 for k,v in pics.items()},os.path.getsize('../game/art3.js')//1024)
