exec(open('talas.py').read().split('im=bg()')[0])
from PIL import ImageOps
import numpy as np
G=(242,194,48);C=(246,238,220);V=(188,211,194);BG=(14,52,34)
PH=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/afc40574-image.jpg')).convert('RGB')
def grad(size,axis,a0,a1,p0,p1):
    w,h=size;n=w if axis=='x' else h
    t=np.clip((np.arange(n)-p0)/(p1-p0),0,1);a=(a0+(a1-a0)*t*t*(3-2*t))*255
    m=np.tile(a,(h,1)) if axis=='x' else np.tile(a[:,None],(1,w))
    return Image.fromarray(m.astype('uint8'),'L')
def tx(d,x,y,s,fo,fill,anchor='la',sh=True):
    if sh:d.text((x+3,y+4),s,font=fo,fill=(0,0,0),anchor=anchor)
    d.text((x,y),s,font=fo,fill=fill,anchor=anchor)
def crest(im,size,x,y):
    c=L['crest'].copy();c.thumbnail((size,size),Image.LANCZOS);im.paste(c,(x,y),c)
def lag(im,size,cx,cy):
    d=ImageDraw.Draw(im);r=size//2;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(246,243,236))
    s=int(size*.86);rv=Image.open('la/laguna.jpg').convert('RGB').resize((s,s),Image.LANCZOS)
    m=Image.new('L',(s,s),0);ImageDraw.Draw(m).ellipse((0,0,s-1,s-1),fill=255);im.paste(rv,(cx-s//2,cy-s//2),m)

# ---------- 1x1 ----------
S=1080;im=Image.new('RGB',(S,S),BG)
p=ImageOps.fit(PH.crop((60,200,1560,1000)),(S,700),Image.LANCZOS,centering=(.5,.4));im.paste(p,(0,0))
im.paste(Image.new('RGB',(S,S),BG),(0,0),grad((S,S),'y',0,1,380,700))
top=Image.new('RGB',(S,130),(0,0,0));im.paste(top,(0,0),grad((S,130),'y',.55,0,0,130))
d=ImageDraw.Draw(im)
tx(d,S//2,34,"AMISTOSO · SÁBADO 19/12",f(SER,30),C,'ma')
crest(im,300,40,575)
d=ImageDraw.Draw(im)
tx(d,370,600,"MARTONA UNITED",f(SER,70),G)
tx(d,365,665,"0 - 0",f(SER,170),C)
lag(im,96,850,770)
tx(d,370,860,"vs Laguna Azul",f(ITA,34),V)
tx(d,618,866,"· equipo de Primera A",f(ITA,28),V)
# banda
d.rectangle((0,915,S,985),fill=G)
tx(d,S//2,950,"¡VALLA INVICTA!",f(SER,52),BG,'mm',sh=False)
# sponsors
row=[('theone-crema.png',230,46),('drmaya-pleno.png',100,62),('b-fp.png',120,52),('b-nr.png',120,52),('sp-c.png',54,54),('b-mia.png',120,52)]
gap=34;x=S/2-(sum(r[1] for r in row)+gap*(len(row)-1))/2
for k,mw,mh in row: flo(im,k,x+mw/2,1032,mw,mh);x+=mw+gap
im.save('la/laguna-1x1.jpg',quality=91)

# ---------- YouTube 1280x720 ----------
YW,YH=1280,720;yt=Image.new('RGB',(YW,YH),BG)
p=ImageOps.fit(PH.crop((60,180,1560,1040)),(940,YH),Image.LANCZOS,centering=(.62,.5));yt.paste(p,(YW-940,0))
yt.paste(Image.new('RGB',(YW,YH),BG),(0,0),grad((YW,YH),'x',1,0,380,600))
d=ImageDraw.Draw(yt)
crest(yt,250,50,40)
d=ImageDraw.Draw(yt)
tx(d,320,70,"MARTONA",f(SER,92),G);tx(d,320,165,"UNITED",f(SER,92),G)
tx(d,50,295,"0 - 0",f(SER,190),C)
lag(yt,84,92,560)
tx(d,150,536,"vs Laguna Azul",f(ITA,40),C)
d.polygon([(40,620),(540,620),(520,680),(20,680)],fill=G)
tx(d,280,650,"¡VALLA INVICTA!",f(SER,46),BG,'mm',sh=False)
yt.save('la/laguna-youtube.jpg',quality=92)
