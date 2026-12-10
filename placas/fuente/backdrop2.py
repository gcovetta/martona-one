exec(open('opts.py').read().split('HDR=(')[0])
def flo(im,key,cx,cy,mw,mh):
    lg=Image.open(key).convert('RGBA');lg.thumbnail((mw,mh),Image.LANCZOS)
    sh=Image.new('RGBA',lg.size,(0,0,0,0));sh.putalpha(lg.split()[3].point(lambda v:int(v*.5)));sh=sh.filter(ImageFilter.GaussianBlur(5))
    x=int(cx-lg.width/2);y=int(cy-lg.height/2);im.paste(sh,(x+3,y+6),sh);im.paste(lg,(x,y),lg)
def wall1(im,top):
    flo(im,'theone-crema.png',W/2-150,top+60,560,84);flo(im,'drmaya-pleno.png',W/2+330,top+60,200,130)
    y=top+175
    for k,cx,mw,mh in [('fp-badge.png',150,170,64),('nr-badge.png',340,150,84),('sp-c.png',515,58,58),('mia-badge.png',705,180,64),('np-negro.png',905,70,70)]:
        flo(im,k,cx,y,mw,mh)
    return y+45
im=bg();d=ImageDraw.Draw(im);G=(242,194,48);C=(246,238,220)
cr=L['crest'].copy();cr.thumbnail((104,104));im.paste(cr,(230,24),cr);d.text((350,52),"MARTONA UNITED",font=f(SER,44),fill=C)
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(800,78),(990,78)],fill=G,width=5)
im.save('plantilla-base.jpg',quality=92);base=im.copy();yb=wall1(im,165);im.save('plantilla-backdrop.jpg',quality=92)
im2=base.copy();d=ImageDraw.Draw(im2);top=210
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+640),30,fill=(10,46,30,245),outline=G,width=4);im2.paste(ov,(0,0),ov)
fb,tw=fit(d,"PRÓXIMO PARTIDO",SER,52,700);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-34),(bx+bw,top-34),(bx+bw-20,top+36),(bx,top+36)],fill=G);ctext(d,top-28,"PRÓXIMO PARTIDO",fb,(16,52,32))
cy=top+262
cr2=L['crest'].copy();cr2.thumbnail((290,290));im2.paste(cr2,(120,cy-145),cr2)
ctext(d,cy-70,"VS",f(SER,110),C)
d.ellipse((690,cy-140,960,cy+130),fill=(246,243,236),outline=(200,190,160),width=3);ctext(d,cy-28,"RIVAL",f(SER,44),(40,60,50),cx=825)
ctext(d,cy+190,"Sábado · 16:30 hs",f(SER,58),C)
ctext(d,cy+268,"De local · en casa",f(ITA,44),(242,194,48))
ctext(d,top+690,"NOS BANCAN",f(ITA,26),(188,211,194))
wall1(im2,top+730)
footer(im2,"¡Vamos Martona!");im2.save('ejemplo-proximo-partido.jpg',quality=90)
