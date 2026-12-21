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
d=ImageDraw.Draw(im);d.ellipse((743,cy-87,917,cy+87),fill=(246,243,236))
rv=Image.open('tb/tb.png').convert('RGBA').resize((136,136),Image.LANCZOS)
im.paste(rv,(830-68,cy-68),rv)
d=ImageDraw.Draw(im);ctext(d,cy-48,"VS",f(SER,84),G)
ctext(d,cy+90,"MARTONA UNITED",f(SER,24),M,cx=250);ctext(d,cy+90,"LOS TALAS BORDO",f(SER,22),M,cx=830)
ctext(d,top+258,"Sábado 12 · 16:00 hs · Cancha 7 · En cancha 15:30",fit(d,"Sábado 12 · 16:00 hs · Cancha 7 · En cancha 15:30",ITA,34,880)[0],G)
# --- info del rival
y0=top+362;box(y0,y0+655);d=ImageDraw.Draw(im);ribbon(d,y0,"EL RIVAL · INFO PARA EL DT",36)
# tiles
tiles=[("9°","de 12 · Senior B"),("10","puntos"),("2-4-5","G · E · P"),("−7","dif. de gol")]
tw2=(900-60)/4
for i,(v,l) in enumerate(tiles):
    x0=90+i*(tw2+20);cx=x0+tw2/2+10
    d.rounded_rectangle((x0,y0+52,x0+tw2,y0+165),18,fill=(20,70,44))
    ctext(d,y0+60,v,fit(d,v,SER,56,tw2-40)[0],C,cx=cx-10);ctext(d,y0+128,l,f(ITA,24),M,cx=cx-10)
# últimos 5
d.text((90,y0+188),"ÚLTIMOS 5",font=f(SER,26),fill=G)
ult=[("G","3-1","Principado"),("G","2-0","Mirasoles S."),("P","1-5","Mirasoles V"),("P","2-5","San Eliseo"),("E","1-1","Horizontes")]
ult=[("P","1-2","San Eliseo"),("P","2-3","Martona Black"),("E","1-1","Santa Juana"),("P","0-3","La Deseada"),("E","0-0","El Venado II")]
col={'G':(46,160,90),'E':(200,170,60),'P':(200,70,60)}
cw=(W-180)/5
for i,(r,s,n) in enumerate(ult):
    x=90+i*cw;cx=x+cw/2-6
    d.rounded_rectangle((x,y0+226,x+cw-12,y0+335),16,fill=(20,70,44))
    d.ellipse((cx-19,y0+236,cx+19,y0+274),fill=col[r]);ctext(d,y0+239,r,f(SER,26),(255,255,255),cx=cx)
    ctext(d,y0+280,s,f(SER,26),C,cx=cx);ctext(d,y0+310,n,fit(d,n,ITA,18,cw-24)[0],M,cx=cx)
# goleadores + claves
d.text((90,y0+362),"GOLEADORES",font=f(SER,26),fill=G)
def foto(path,cx,ytop,nombre,goles):
    global d
    S_=62;src=Image.open(path).convert('RGBA');w_,h_=src.size;cxs,cys=w_//2,int(h_*0.51);r_=min(cxs,cys)-16
    ph=src.crop((cxs-r_,cys-r_,cxs+r_,cys+r_)).resize((S_,S_),Image.LANCZOS)
    mk1=Image.new('L',(S_,S_),0);ImageDraw.Draw(mk1).ellipse((0,0,S_-1,S_-1),fill=255);ph.putalpha(mk1)
    d.ellipse((cx-S_//2-4,ytop-4,cx+S_//2+4,ytop+S_+4),fill=G);im.paste(ph,(cx-S_//2,ytop),ph);d=ImageDraw.Draw(im)
    ctext(d,ytop+S_+5,nombre+"  "+str(goles),f(SER,24),C,cx=cx)
d.text((90,y0+402),"Juan Manuel González",font=f(SER,28),fill=C);d.text((448,y0+402),"4",font=f(SER,28),fill=G)
d.text((90,y0+444),"Fernández, Acuña, Sánchez",font=fit(d,"Fernández, Acuña, Sánchez",SER,24,330)[0],fill=M);d.text((440,y0+444),"2 c/u",font=f(SER,22),fill=G)
d.text((90,y0+514),"VS LA MARTONA BLACK",font=f(SER,26),fill=G)
d.rounded_rectangle((90,y0+550,470,y0+634),16,fill=(20,70,44))
d.text((108,y0+557),"Black 3 – 2 Los Talas",font=fit(d,"Black 3 – 2 Los Talas",SER,30,345)[0],fill=C)
d.text((108,y0+597),"Fecha 8 · 17 de octubre",font=fit(d,"Fecha 8 · 17 de octubre",ITA,22,345)[0],fill=M)
d.line([(500,y0+366),(500,y0+620)],fill=(60,110,80),width=2)
d.text((530,y0+362),"CLAVES",font=f(SER,26),fill=G)
claves=["Hace 5 partidos que no gana (3 derrotas y 2 empates)","No hizo goles en sus últimos 2 partidos","Ganó 2 de 11: a Principado (último) y a Mirasoles V"]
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
footer(im,"¡Vamos Martona!");im.save('tb/proximo-talas-dt.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('tb/prevdt.jpg')
