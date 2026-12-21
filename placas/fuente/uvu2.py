exec(open('backdrop2.py').read().split("im=bg();d=ImageDraw.Draw(im);G=")[0])
G=(242,194,48);C=(246,238,220);M=(188,211,194);DK=(16,52,32)
im=Image.open('plantilla-base.jpg').convert('RGB');top=200
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+340),28,fill=(10,46,30,245),outline=G,width=4);im.paste(ov,(0,0),ov)
d=ImageDraw.Draw(im)
fb,tw=fit(d,"AMISTOSO DE ENTRENAMIENTO",SER,40,640);bw=tw+70;bx=(W-bw)//2;d.polygon([(bx+18,top-28),(bx+bw,top-28),(bx+bw-18,top+30),(bx,top+30)],fill=G);ctext(d,top-23,"AMISTOSO DE ENTRENAMIENTO",fb,DK)
esc=Image.open('/home/claude/martona-one/logos/escudo.png').convert('RGBA');esc.thumbnail((150,150),Image.LANCZOS)
cy=top+128
for cx in (250,830):im.paste(esc,(cx-esc.width//2,cy-esc.height//2),esc)
d=ImageDraw.Draw(im);ctext(d,cy-34,"VS",f(SER,72),G)
ctext(d,cy-40,"UNITED",f(SER,44),C,cx=470) if False else None
ctext(d,top+212,"UNITED  vs  UNITED",f(SER,48),C)
ctext(d,top+272,"Sábado 19/12 · 15:00 hs",f(ITA,36),G)
# espacio para pegar la imagen (4:3)
fw,fh=600,450;fx,fy=(W-fw)//2,top+368
ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov);od.rounded_rectangle((fx,fy,fx+fw,fy+fh),22,fill=(255,255,255,18))
for i in range(fx+22,fx+fw-22,28):od.line([(i,fy),(i+14,fy)],fill=G,width=3);od.line([(i,fy+fh),(i+14,fy+fh)],fill=G,width=3)
for j in range(fy+22,fy+fh-22,28):od.line([(fx,j),(fx,j+14)],fill=G,width=3);od.line([(fx+fw,j),(fx+fw,j+14)],fill=G,width=3)
im.paste(ov,(0,0),ov);d=ImageDraw.Draw(im)
ctext(d,fy+fh//2-18,"tu imagen acá",f(ITA,32),(120,150,130))
# sponsors compactos
y0=fy+fh+14;ctext(d,y0,"NOS BANCAN",f(ITA,24),M)
flo(im,'theone-crema.png',W/2-110,y0+78,360,56);flo(im,'drmaya-pleno.png',W/2+250,y0+76,140,86)
row=[('b-fp.png',130,52),('b-nr.png',130,52),('sp-c.png',54,54),('b-mia.png',130,52)];gap=28
x=W/2-(sum(r[1] for r in row)+gap*4)/2
for k,mw,mh in row:flo(im,k,x+mw/2,y0+160,mw,mh);x+=mw+gap
footer(im,"¡Vamos Martona!");im.save('uvu/united-vs-united-espacio.jpg',quality=92)
