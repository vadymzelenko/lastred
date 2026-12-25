import sys,re
from playwright.sync_api import sync_playwright
from PIL import Image
U='http://localhost:8123/'
def mont(S,n,h=560,cols=8):
    I=[Image.open(f'z/{f}.png').convert('RGB') for f in S];w=max(int(i.width*h/i.height) for i in I)+8;R=(len(I)+cols-1)//cols;M=Image.new('RGB',(w*min(cols,len(I)),(h+8)*R),(90,90,200))
    for k,i in enumerate(I):M.paste(i.resize((int(i.width*h/i.height),h)),(k%cols*w,k//cols*(h+8)))
    M.save(n)
