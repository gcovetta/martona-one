exec(open('talas.py').read().split('base=im.copy()')[0])
from PIL import ImageOps
import os
_o=Image.open
def _op(p,*a,**k):
    if isinstance(p,str) and not os.path.exists(p) and os.path.exists('logos/'+p): p='logos/'+p
    return _o(p,*a,**k)
Image.open=_op
d=ImageDraw.Draw(im)
# marcador
cy=255
cr2=L['crest'].copy();cr2.thumbnail((200,200));im.paste(cr2,(150,cy-100),cr2)
d.ellipse((790,cy-100,990,cy+100),fill=(246,243,236))
rv=Image.open('tb/tb.png').convert('RGBA').resize((150,150),Image.LANCZOS);im.paste(rv,(890-75,cy-75),rv)
d=ImageDraw.Draw(im)
ctext(d,cy-105,"3 - 1",f(SER,132),C)
ctext(d,cy+62,"¡GANAMOS!",f(SER,40),G)
# foto del plantel
ph=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/a6b3d550-image.jpg')).convert('RGB');print(ph.size)
ph=ph.crop((330,640,2270,1610));ph=ImageOps.fit(ph,(940,440),Image.LANCZOS)
mk=Image.new('L',ph.size,0);ImageDraw.Draw(mk).rounded_rectangle((0,0,939,439),26,fill=255)
py=395
ImageDraw.Draw(im).rounded_rectangle((66,py-4,1014,py+444),30,fill=G)
im.paste(ph,(70,py),mk)
d=ImageDraw.Draw(im)
# goleadores con pelotitas dibujadas
gf=f(SER,36);names=["Kevin","Gonza","Mati"];gap=56;R=15
ws=[d.textlength(n,font=gf) for n in names];tot=sum(w+2*R+12 for w in ws)+gap*(len(names)-1)
x=(W-tot)/2;yy=py+462
for n,w in zip(names,ws):
    cx=x+R;cyb=yy+25
    d.ellipse((cx-R,cyb-R,cx+R,cyb+R),fill=(246,243,236),outline=(20,20,20),width=2)
    d.regular_polygon((cx,cyb,7),5,fill=(20,20,20))
    d.text((x+2*R+12,yy),n,font=gf,fill=C);x+=w+2*R+12+gap
ctext(d,py+512,"vs Los Talas Bordo · Sábado 12/12",f(ITA,28),(188,211,194))
ctext(d,py+558,"NOS BANCAN",f(ITA,24),(188,211,194))
wall1(im,py+582)
footer(im,"¡Vamos Martona!");im.save('tb/resultado-talas-3-1.jpg',quality=90)
