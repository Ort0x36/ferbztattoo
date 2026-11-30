"""Gera img/rosto-estencil.jpg: a peça do rosto como estêncil roxo sobre a pele, antes da tinta (efeito do topo)."""
from PIL import Image, ImageFilter
import numpy as np, pathlib
IMG = pathlib.Path(__file__).resolve().parent.parent / "img"
src=Image.open(IMG/'rosto.jpg').convert('RGB'); W,H=src.size
g=np.array(src.convert('L')).astype(float)
y0,y1,x0,x1=int(.35*H),int(.655*H),int(.45*W),int(.705*W)
reg=np.zeros((H,W),bool); reg[y0:y1,x0:x1]=True
ink=(g<75)&reg
inkm=Image.fromarray((ink*255).astype('uint8')).filter(ImageFilter.MedianFilter(5))
ink=np.array(inkm)>128
dil=np.array(inkm.filter(ImageFilter.MaxFilter(13)))>128
foto=np.array(src).astype(float); fill=foto.copy()
for it in range(40):
    bl=np.array(Image.fromarray(fill.astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(float)
    fill[dil]=bl[dil]
cinza=fill.mean(axis=2,keepdims=True); base=(fill*.55+cinza*.45)*.8+40
er=np.array(inkm.filter(ImageFilter.MinFilter(5)))>128
contorno=ink&~er
borda=np.zeros((H,W),bool); borda[y0+4:y1-5,x0+4:x1-4]=True
contorno&=borda
cm=Image.fromarray((contorno*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.7))
c=np.array(cm).astype(float)[...,None]/255; roxo=np.array([92,62,205],float)
out=base*(1-c*.92)+roxo*c*.92
halo=np.array(cm.filter(ImageFilter.GaussianBlur(6))).astype(float)[...,None]/255
out=out*(1-halo*.2)+roxo*halo*.2
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(IMG/'rosto-estencil.jpg',quality=84,progressive=True,optimize=True)
print("rosto-estencil.jpg ok")
