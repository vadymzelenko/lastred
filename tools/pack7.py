import json,io,base64,glob,os
from PIL import Image
M={'gorod7':'k0_*','tkani':'k1_*','ilva':'k2_*','okna':'k6_*','dar':'m47_*','stupka':'m48_*','rost7':'m49_*','uhod':'m43_*','stol':'m31_*','nebo':'m60_*','maki':'m61_*','zabor':'m62_*','doroga':'m63_*','rostok':'m64_*','vedra':'m66_*','vedra2':'n66_*'}
O={}
for n,g in M.items():
    fs=sorted(glob.glob(f'f/{g}.raw'));fs=fs[::-1] if n=='okna' else fs
    b=io.BytesIO();Image.frombytes('L',(128,128*len(fs)),b''.join(open(f,'rb').read() for f in fs)).save(b,'PNG',optimize=True);O[n]=[len(fs),base64.b64encode(b.getvalue()).decode()];print(n,len(fs),len(O[n][1])//1024)
open('../game/art7.js','w').write('// ===== КАРТИНКИ ФИНАЛА =====\n// каждый пиксель хранит и свет, и из чего он: небо, трава, крыша, кожа. Краски в final.html\nwindow.ART7='+json.dumps(O)+';\n');print(os.path.getsize('../game/art7.js')//1024)
