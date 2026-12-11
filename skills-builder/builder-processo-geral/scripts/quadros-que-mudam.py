# Lista os quadros que mudaram e monta folhas de contato (s0.jpg, s1.jpg...). Uso: python quadros-que-mudam.py <pasta>
import sys,glob,os
from PIL import Image,ImageChops
fs=sorted(glob.glob(os.path.join(sys.argv[1],'f*.jpg'))); keep=[fs[0]]
for a,b in zip(fs,fs[1:]):
    d=ImageChops.difference(Image.open(a).convert('L'),Image.open(b).convert('L')).getbbox()
    if d and (d[2]-d[0])*(d[3]-d[1])>400: keep.append(b)
print(len(keep),'quadros com mudança')
for n in range(0,len(keep),12):
    ims=[Image.open(f) for f in keep[n:n+12]]; w,h=ims[0].size; w//=2; h//=2
    sh=Image.new('RGB',(w*3,h*4),'white')
    for i,im in enumerate(ims): sh.paste(im.resize((w,h)),((i%3)*w,(i//3)*h))
    sh.save(os.path.join(sys.argv[1],f's{n//12}.jpg'))
