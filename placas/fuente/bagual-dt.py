import os
exec(open('backdrop2.py').read().split("im=bg();d=ImageDraw.Draw(im);G=")[0])
G=(242,194,48);C=(246,238,220);M=(188,211,194);DK=(16,52,32)
im=Image.open('plantilla-base.jpg').convert('RGB');top=180
def box(y0,y1):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((60,y0,W-60,y1),26,fill=(10,46,30,240),outline=G,width=3);im.paste(ov,(0,0),ov)
def ribbon(d,y,t,sz=40):
    fb,tw=fit(d,t,SER,sz,700);bw=tw+70;bx=(W-bw)//2;d.polygon([(bx+18,y-26),(bx+bw,y-26),(bx+bw-18,y+30),(bx,y+30)],fill=G);ctext(d,y-21,t,fb,DK)
# --- partido compacto
box(top,top+315);d=ImageDraw.Draw(im);ribbon(d,top,"PRÓXIMO PARTIDO")
cy=top+138
esc=Image.open('logos/escudo.png' if os.path.exists('logos/escudo.png') else '/home/claude/martona-one/logos/escudo.png').convert('RGBA');esc.thumbnail((170,170),Image.LANCZOS);im.paste(esc,(250-esc.width//2,cy-esc.height//2),esc)
d=ImageDraw.Draw(im);d.ellipse((745,cy-85,915,cy+85),fill=(246,243,236),outline=(200,190,160),width=3)
rv=Image.open('bagual-hd.png').convert('RGBA');rv.thumbnail((118,92),Image.LANCZOS);im.paste(rv,(830-rv.width//2,cy-rv.height//2),rv)
d=ImageDraw.Draw(im);ctext(d,cy-48,"VS",f(SER,84),G)
ctext(d,cy+90,"MARTONA UNITED",f(SER,24),M,cx=250);ctext(d,cy+90,"EL BAGUAL",f(SER,24),M,cx=830)
ctext(d,top+258,"Sábado 12 de diciembre · Horario y cancha a confirmar",fit(d,"Sábado 12 de diciembre · Horario y cancha a confirmar",ITA,34,880)[0],G)
# --- info del rival
y0=top+362;box(y0,y0+655);d=ImageDraw.Draw(im);ribbon(d,y0,"EL RIVAL · INFO PARA EL DT",36)
# tiles
tiles=[("8°","de 12"),("13","puntos"),("3-4-4","G · E · P"),("−9","dif. de gol")]
tw2=(900-60)/4
for i,(v,l) in enumerate(tiles):
    x0=90+i*(tw2+20);cx=x0+tw2/2+10
    d.rounded_rectangle((x0,y0+52,x0+tw2,y0+165),18,fill=(20,70,44))
    ctext(d,y0+60,v,fit(d,v,SER,56,tw2-40)[0],C,cx=cx-10);ctext(d,y0+128,l,f(ITA,24),M,cx=cx-10)
# últimos 5
d.text((90,y0+188),"ÚLTIMOS 5",font=f(SER,26),fill=G)
ult=[("G","3-1","Principado"),("G","2-0","Mirasoles S."),("P","1-5","Mirasoles V"),("P","2-5","San Eliseo"),("E","1-1","Horizontes")]
ult=[("E","1-1","Horizontes"),("P","2-4","El Lauquen"),("G","3-1","Principado"),("G","2-0","Mirasoles S."),("P","1-5","Mirasoles V"),("P","2-5","San Eliseo")][1:]
col={'G':(46,160,90),'E':(200,170,60),'P':(200,70,60)}
cw=(W-180)/5
for i,(r,s,n) in enumerate(ult):
    x=90+i*cw;cx=x+cw/2-6
    d.rounded_rectangle((x,y0+226,x+cw-12,y0+335),16,fill=(20,70,44))
    d.ellipse((cx-19,y0+236,cx+19,y0+274),fill=col[r]);ctext(d,y0+239,r,f(SER,26),(255,255,255),cx=cx)
    ctext(d,y0+280,s,f(SER,26),C,cx=cx);ctext(d,y0+310,n,fit(d,n,ITA,18,cw-24)[0],M,cx=cx)
# goleadores + claves
d.text((90,y0+362),"GOL REPARTIDO",font=f(SER,26),fill=G)
d.text((90,y0+402),"14 goles de 9 jugadores",font=f(SER,28),fill=C)
d.text((90,y0+440),"El que más: Cano (3)",font=f(ITA,26),fill=M)
d.text((90,y0+492),"VS LA MARTONA BLACK",font=f(SER,26),fill=G)
d.rounded_rectangle((90,y0+530,470,y0+618),16,fill=(20,70,44))
d.text((108,y0+538),"Black 6 – 1 Bagual",font=f(SER,30),fill=C)
d.text((108,y0+580),"Fecha 1 · 22 de agosto",font=fit(d,"Fecha 1 · 22 de agosto",ITA,22,345)[0],fill=M)
d.line([(500,y0+366),(500,y0+620)],fill=(60,110,80),width=2)
d.text((530,y0+362),"CLAVES",font=f(SER,26),fill=G)
claves=["Firme atrás contra los de arriba: 0-0 con La Deseada (1°)","Se cayó al final: 10 goles en contra en sus últimos 3"]
yy=y0+404;fb=f(SER,24)
for c in claves:
    words=c.split();line='';lines=[]
    for w_ in words:
        t=(line+' '+w_).strip()
        if d.textlength(t,font=fb)>440:lines.append(line);line=w_
        else:line=t
    lines.append(line)
    d.ellipse((532,yy+10,544,yy+22),fill=G)
    for j,l in enumerate(lines):d.text((556,yy+j*30),l,font=fb,fill=C)
    yy+=len(lines)*30+14
ph=Image.open('/mnt/user-data/uploads/35a164df-image.png').convert('RGBA').crop((128-108,130-108,128+108,130+108)).resize((84,84),Image.LANCZOS)
mk=Image.new('L',(84,84),0);ImageDraw.Draw(mk).ellipse((0,0,83,83),fill=255);ph.putalpha(mk)
yy-=2;d.ellipse((528,yy-4,620,yy+88),fill=G);im.paste(ph,(532,yy),ph);d=ImageDraw.Draw(im)
d.text((636,yy+6),"Ojo con Cano",font=f(SER,28),fill=G)
d.text((636,yy+44),"3 goles en los últimos 4",font=f(SER,24),fill=C)
footer(im,"¡Vamos Martona!");im.save('bagual/proximo-bagual-dt.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('bagual/prevdt.jpg')
