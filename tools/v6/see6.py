from PIL import Image
import glob
C=((40,38,35),(250,250,250),(214,36,40))
S=Image.new('RGB',(4*390,3*390),(90,90,200))
for i in range(11):
    im=Image.new('RGB',(128,128));im.putdata([C[c] for c in open(sorted(glob.glob(f'm/{40+i}_*.raw'))[0],'rb').read()]);S.paste(im.resize((384,384),0),(i%4*390,i//4*390))
S.save('../ui.png')
