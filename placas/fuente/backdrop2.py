exec(open('opts.py').read().split('HDR=(')[0])
def wall1(im,top):
    gx=18;w=170
    lg=Image.open('theone-crema.png');lg.thumbnail((600,90),Image.LANCZOS)
    sh=Image.new('RGBA',lg.size,(0,0,0,0));sh.putalpha(lg.split()[3].point(lambda v:int(v*.5)));sh=sh.filter(ImageFilter.GaussianBlur(5));im.paste(sh,((W-lg.width)//2+3,top+5+6),sh)
    im.paste(lg,((W-lg.width)//2,top+5),lg);y=top+lg.height+26;h=78
    x0=(W-(2*w+gx+w+gx+w))//2;tile(im,x0,y,2*w+gx,h,'drmaya');tile(im,x0+2*w+2*gx,y,w,h,'fp');tile(im,x0+3*w+3*gx,y,w,h,'nr')
    y+=h+12;h2=62;w3=150;x0=int((W-(3*w3+2*gx))/2)
    for i,k in enumerate(['sp','mia','np']): tile(im,x0+i*(w3+gx),y,w3,h2,k)
    return y+h2
im=bg();d=ImageDraw.Draw(im);G=(242,194,48);C=(246,238,220)
cr=L['crest'].copy();cr.thumbnail((104,104));im.paste(cr,(230,24),cr);d.text((350,52),"MARTONA UNITED",font=f(SER,44),fill=C)
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(800,78),(990,78)],fill=G,width=5)
yb=wall1(im,165);im.save('plantilla-backdrop.jpg',quality=92)
im2=im.copy();d=ImageDraw.Draw(im2);top=yb+112
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+640),30,fill=(10,46,30,245),outline=G,width=4);im2.paste(ov,(0,0),ov)
fb,tw=fit(d,"PRÓXIMO PARTIDO",SER,52,700);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-34),(bx+bw,top-34),(bx+bw-20,top+36),(bx,top+36)],fill=G);ctext(d,top-28,"PRÓXIMO PARTIDO",fb,(16,52,32))
cy=top+262
cr2=L['crest'].copy();cr2.thumbnail((290,290));im2.paste(cr2,(120,cy-145),cr2)
ctext(d,cy-70,"VS",f(SER,110),C)
d.ellipse((690,cy-140,960,cy+130),fill=(246,243,236),outline=(200,190,160),width=3);ctext(d,cy-28,"RIVAL",f(SER,44),(40,60,50),cx=820)
ctext(d,cy+190,"Sábado · 16:30 hs",f(SER,58),C)
ctext(d,cy+268,"De local · en casa",f(ITA,44),(242,194,48))
footer(im2,"¡Vamos Martona!");im2.save('ejemplo-proximo-partido.jpg',quality=90);print(yb,cy+260,H-140)
