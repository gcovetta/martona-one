exec(open('opts.py').read().split('HDR=(')[0])
def wall1(im,top):
    gx=24;w=(W-5*gx)/4
    tile(im,gx,top,W-2*gx,130,'theone');y=top+130+16;h=124
    tile(im,gx,y,int(2*w+gx),h,'drmaya');tile(im,int(gx+2*(w+gx)),y,int(w),h,'fp');tile(im,int(gx+3*(w+gx)),y,int(w),h,'nr')
    y+=h+16;h2=100;w3=int(w);x0=int((W-(3*w3+2*gx))/2)
    for i,k in enumerate(['sp','mia','np']): tile(im,x0+i*(w3+gx),y,w3,h2,k)
    return y+h2
im=bg();d=ImageDraw.Draw(im);G=(242,194,48);C=(246,238,220)
cr=L['crest'].copy();cr.thumbnail((104,104));im.paste(cr,(230,24),cr);d.text((350,52),"MARTONA UNITED",font=f(SER,44),fill=C)
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(800,78),(990,78)],fill=G,width=5)
yb=wall1(im,170);im.save('plantilla-backdrop.jpg',quality=92)
im2=im.copy();d=ImageDraw.Draw(im2);top=yb+60
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+500),30,fill=(10,46,30,245),outline=G,width=4);im2.paste(ov,(0,0),ov)
fb,tw=fit(d,"PRÓXIMO PARTIDO",SER,52,700);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-34),(bx+bw,top-34),(bx+bw-20,top+36),(bx,top+36)],fill=G);ctext(d,top-28,"PRÓXIMO PARTIDO",fb,(16,52,32))
cy=top+215
cr2=L['crest'].copy();cr2.thumbnail((250,250));im2.paste(cr2,(140,cy-125),cr2)
ctext(d,cy-60,"VS",f(SER,96),C)
d.ellipse((700,cy-120,940,cy+120),fill=(246,243,236),outline=(200,190,160),width=3);ctext(d,cy-28,"RIVAL",f(SER,44),(40,60,50),cx=820)
ctext(d,cy+160,"Sábado · 16:30 hs",f(SER,46),C)
ctext(d,cy+222,"De local · en casa",f(ITA,38),(242,194,48))
footer(im2,"¡Vamos Martona!");im2.save('ejemplo-proximo-partido.jpg',quality=90);print(yb,cy+260,H-140)
