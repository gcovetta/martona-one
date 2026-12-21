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
Dd=166;bgc=Image.new('RGB',(Dd,Dd),(49,46,147));rv=Image.open('st/st.jpg').convert('RGB');rv=rv.resize((int(Dd*1.02),int(rv.height*Dd*1.02/rv.width)),Image.LANCZOS);bgc.paste(rv,((Dd-rv.width)//2,(Dd-rv.height)//2))
mk0=Image.new('L',(Dd,Dd),0);ImageDraw.Draw(mk0).ellipse((0,0,Dd-1,Dd-1),fill=255);im.paste(bgc,(830-Dd//2,cy-Dd//2),mk0)
d=ImageDraw.Draw(im);ctext(d,cy-48,"VS",f(SER,84),G)
ctext(d,cy+90,"MARTONA UNITED",f(SER,24),M,cx=250);ctext(d,cy+90,"ST. THOMAS OESTE",f(SER,22),M,cx=830)
ctext(d,top+258,"Sábado 12 · 16:00 hs · De local, Cancha 7",fit(d,"Sábado 12 · 16:00 hs · De local, Cancha 7",ITA,34,880)[0],G)
# --- info del rival
y0=top+362;box(y0,y0+655);d=ImageDraw.Draw(im);ribbon(d,y0,"EL RIVAL · INFO PARA EL DT",36)
# tiles
tiles=[("6°","de 14 · Senior A"),("21","puntos"),("7-0-6","G · E · P"),("−3","dif. de gol")]
tw2=(900-60)/4
for i,(v,l) in enumerate(tiles):
    x0=90+i*(tw2+20);cx=x0+tw2/2+10
    d.rounded_rectangle((x0,y0+52,x0+tw2,y0+165),18,fill=(20,70,44))
    ctext(d,y0+60,v,fit(d,v,SER,56,tw2-40)[0],C,cx=cx-10);ctext(d,y0+128,l,f(ITA,24),M,cx=cx-10)
# últimos 5
d.text((90,y0+188),"ÚLTIMOS 5",font=f(SER,26),fill=G)
ult=[("G","3-1","Principado"),("G","2-0","Mirasoles S."),("P","1-5","Mirasoles V"),("P","2-5","San Eliseo"),("E","1-1","Horizontes")]
ult=[("P","0-6","La Martona"),("P","1-4","Los Naranjos"),("G","3-1","Santa Rita"),("P","0-2","Los Rosales"),("P","1-3","Don Joaquín")]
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
foto('/mnt/user-data/uploads/58138ce0-image.png',185,y0+398,"Torres",6)
foto('/mnt/user-data/uploads/34c76eb3-image.png',375,y0+398,"Almada",4)
d.text((90,y0+514),"VS LA MARTONA",font=f(SER,26),fill=G)
d.rounded_rectangle((90,y0+550,470,y0+634),16,fill=(20,70,44))
d.text((108,y0+557),"La Martona 6 – 0 St. Thomas",font=fit(d,"La Martona 6 – 0 St. Thomas",SER,30,345)[0],fill=C)
d.text((108,y0+597),"Fecha 9 · 24 de octubre",font=fit(d,"Fecha 9 · 24 de octubre",ITA,22,345)[0],fill=M)
d.line([(500,y0+366),(500,y0+620)],fill=(60,110,80),width=2)
d.text((530,y0+362),"CLAVES",font=f(SER,26),fill=G)
claves=["Juega en Senior A, una división más arriba","Sin puntos ante el top 5: 3 goles a favor y 18 en contra","Llega en baja: perdió 4 de los últimos 5"]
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
footer(im,"¡Vamos Martona!");im.save('st/proximo-stthomas-dt.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('st/prevdt.jpg')
