exec(open('talas.py').read().split('base=im.copy()')[0])
from PIL import ImageOps
d=ImageDraw.Draw(im)
ctext(d,150,"SE CIERRA EL AÑO",f(SER,62),C)
ctext(d,228,"BIEN A LO UNITED",f(SER,84),G)
ph=Image.open('/mnt/user-data/uploads/1b736ffc-image.png').convert('RGB')
fw,fh=700,600
ph=ImageOps.fit(ph,(fw,fh),Image.LANCZOS,centering=(0.5,0.42))
x0=(W-fw)//2;y0=370
mk=Image.new('L',(fw,fh),0);ImageDraw.Draw(mk).rounded_rectangle((0,0,fw-1,fh-1),28,fill=255)
ImageDraw.Draw(im).rounded_rectangle((x0-5,y0-5,x0+fw+4,y0+fh+4),32,fill=G)
im.paste(ph,(x0,y0),mk)
d=ImageDraw.Draw(im)
ctext(d,995,"Sábado 26/12",f(SER,72),C)
ctext(d,1083,"Ya somos 16 confirmados",f(ITA,42),G)
footer(im,"¡Vamos Martona!");im.save('/tmp/asado/placa-asado.jpg',quality=90)
