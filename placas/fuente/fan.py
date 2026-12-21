exec(open('backdrop2.py').read().split("im=bg();d=ImageDraw.Draw(im);G=")[0])
G=(242,194,48);C=(246,238,220)
im=Image.open('plantilla-base.jpg').convert('RGB');d=ImageDraw.Draw(im);top=200
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+700),30,fill=(10,46,30,245),outline=G,width=4);im.paste(ov,(0,0),ov)
fb,tw=fit(d,"NUEVO SPONSOR",SER,52,700);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-34),(bx+bw,top-34),(bx+bw-20,top+36),(bx,top+36)],fill=G);ctext(d,top-28,"NUEVO SPONSOR",fb,(16,52,32))
# halo + logo
gl=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(gl).ellipse((W/2-250,top+50,W/2+250,top+480),fill=(242,194,48,70));gl=gl.filter(ImageFilter.GaussianBlur(40));im.paste(gl,(0,0),gl)
flo(im,'fantoche-c.png',W/2,top+262,340,340)
d=ImageDraw.Draw(im)
ctext(d,top+448,"¡Bienvenido, Fantoche!",fit(d,"¡Bienvenido, Fantoche!",SER,68,860)[0],C)
ctext(d,top+530,"Se suma a la familia de Martona United",f(ITA,38),G)
fp=f(SER,30);lab="Su logo va en el  PANTALÓN  y en la  MANGA"
ctext(d,top+578,"Con su logo atrás, en el pantalón",f(SER,32),(188,211,194))
bt="¡CAMISETA COMPLETA! Ya no quedan lugares para sponsors";bf=fit(d,bt,SER,28,780)[0];bw2=d.textlength(bt,font=bf)+60
d.rounded_rectangle((W/2-bw2/2,top+630,W/2+bw2/2,top+678),24,fill=G);ctext(d,top+635,bt,bf,(16,52,32))
ctext(d,top+735,"NOS BANCAN",f(ITA,26),(188,211,194))
t2=top+770
flo(im,'theone-crema.png',W/2-140,t2+50,500,80);flo(im,'drmaya-pleno.png',W/2+320,t2+48,200,124)
y=t2+165
row=[('b-fp.png',150,66),('b-nr.png',150,66),('sp-c.png',70,70),('b-mia.png',150,66),('np-negro.png',74,74),('fantoche-c.png',78,78)];gap=34
x=W/2-(sum(r[1] for r in row)+gap*(len(row)-1))/2
for k,mw,mh in row:
    flo(im,k,x+mw/2,y,mw,mh);x+=mw+gap
footer(im,"¡Vamos Martona!");im.save('fan/bienvenido-fantoche.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('fan/prev.jpg')
