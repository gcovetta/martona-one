exec(open('opts.py').read().split('HDR=(')[0])
def flo(im,key,cx,cy,mw,mh):
    lg=Image.open(key).convert('RGBA');lg.thumbnail((mw,mh),Image.LANCZOS)
    sh=Image.new('RGBA',lg.size,(0,0,0,0));sh.putalpha(lg.split()[3].point(lambda v:int(v*.5)));sh=sh.filter(ImageFilter.GaussianBlur(5))
    x=int(cx-lg.width/2);y=int(cy-lg.height/2);im.paste(sh,(x+3,y+6),sh);im.paste(lg,(x,y),lg)
def wall1(im,top):
    # tamaños según aporte: The One $1.300.000, Dr. Maya $1.100.000, resto $350.000 c/u (todos iguales)
    flo(im,'theone-crema.png',W/2-140,top+62,540,84);flo(im,'drmaya-pleno.png',W/2+320,top+58,220,136)
    y=top+204
    _row=[('b-fp.png',168,72),('b-nr.png',168,72),('sp-c.png',76,76),('b-mia.png',168,72)]  # NP se bajó (dic 2026)
    _x=W/2-(sum(r[1] for r in _row)+56*(len(_row)-1))/2
    for k,mw,mh in _row:
        flo(im,k,_x+mw/2,y,mw,mh);_x+=mw+56
    return y+40
im=bg();d=ImageDraw.Draw(im);G=(242,194,48);C=(246,238,220)
cr=L['crest'].copy();cr.thumbnail((104,104));im.paste(cr,(230,24),cr);d.text((350,52),"MARTONA UNITED",font=f(SER,44),fill=C)
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(800,78),(990,78)],fill=G,width=5)
base=im.copy();yb=wall1(im,165);
im2=base.copy();d=ImageDraw.Draw(im2);top=210
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+640),30,fill=(10,46,30,245),outline=G,width=4);im2.paste(ov,(0,0),ov)
fb,tw=fit(d,"PRÓXIMO PARTIDO",SER,52,700);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-34),(bx+bw,top-34),(bx+bw-20,top+36),(bx,top+36)],fill=G);ctext(d,top-28,"PRÓXIMO PARTIDO",fb,(16,52,32))
cy=top+262
cr2=L['crest'].copy();cr2.thumbnail((290,290));im2.paste(cr2,(120,cy-145),cr2)
ctext(d,cy-70,"VS",f(SER,110),C)
d.ellipse((686,cy-144,964,cy+134),fill=(246,243,236))
D=262;bgc=Image.new('RGB',(D,D),(49,46,147));rv=Image.open('st/st.jpg').convert('RGB');rv=rv.resize((int(rv.width*D*1.02/rv.width),int(rv.height*D*1.02/rv.width)),Image.LANCZOS);bgc.paste(rv,((D-rv.width)//2,(D-rv.height)//2))
mk=Image.new('L',(D,D),0);ImageDraw.Draw(mk).ellipse((0,0,D-1,D-1),fill=255);im2.paste(bgc,(825-D//2,cy-5-D//2),mk);d=ImageDraw.Draw(im2)
ctext(d,cy+150,"MARTONA UNITED",f(SER,30),(188,211,194),cx=265);ctext(d,cy+150,"ST. THOMAS OESTE",f(SER,28),(188,211,194),cx=825)
ctext(d,cy+205,"Sábado 12 · 16:00 hs",f(SER,58),C)
ctext(d,cy+280,"De local · Cancha 7",f(ITA,42),(242,194,48))
ctext(d,top+690,"NOS BANCAN",f(ITA,26),(188,211,194))
wall1(im2,top+730)
footer(im2,"¡Vamos Martona!");im2.save('st/proximo-stthomas.jpg',quality=90)
