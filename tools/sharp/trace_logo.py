# Vector KMAC wordmark traced from the 1206px original (the original raster is soft at retina sizes).
import subprocess, re, sys, numpy as np
from PIL import Image, ImageFilter
SRC='/mnt/project-files/kmac-logo/kmac-logo-transparent.png'
im=Image.open(SRC).convert('RGBA'); W,H=im.size
TOP=212  # wordmark rows; maker emblems sit below
im=im.crop((0,0,W,TOP)); S=6
big=im.resize((W*S,TOP*S),Image.LANCZOS)
a=np.array(big).astype(float); r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
lum=.3*r+.59*g+.11*b
masks={
 'black': al>128,
 'red': (al>128)&(r>140)&(g<130)&(b<130),
 'white': (al>128)&(lum>175),
}
paths={}
for k,m in masks.items():
    img=Image.fromarray(np.where(m,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(S*0.9)).point(lambda v:0 if v<128 else 255)
    img.convert('1').save(f'{k}.pbm')
    subprocess.run(['potrace','-s','-t','40','-a','1.1','-O','0.6','-u','10',f'{k}.pbm','-o',f'{k}.svg'],check=True)
    s=open(f'{k}.svg').read()
    g=re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>',s,re.S)
    paths[k]=(g.group(1),re.sub(r'\s+',' ',g.group(2)))
fill={'white':'#fff','red':'#d93a2b','black':'#111'}
body=''.join(f'<g transform="{t}" fill="{fill[k]}" stroke="none">{p}</g>' for k,(t,p) in paths.items())
pw,ph=W*S,TOP*S
out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {pw} {ph}" role="img" aria-label="KMAC Auto">{body}</svg>'
# potrace transform uses pt units = px at 72dpi which equals px here
open(sys.argv[1],'w').write(out); print(len(out))
