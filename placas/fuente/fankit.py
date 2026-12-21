exec(open('backdrop2.py').read().split("im=bg();d=ImageDraw.Draw(im);G=")[0])
G=(242,194,48);C=(246,238,220)
k=Image.open('/home/claude/martona-one/kits/nobg/kit-titular.webp').convert('RGBA')
S=3;k=k.resize((k.width*S,k.height*S),Image.LANCZOS)
lg=Image.open('fan/fantoche.png').convert('RGBA')
def put(cx,cy,sz):
    l=lg.copy();l.thumbnail((sz*S,sz*S),Image.LANCZOS);k.alpha_composite(l,(int(cx*S-l.width/2),int(cy*S-l.height/2)))
put(960,332,34)
im=Image.open('plantilla-base.jpg').convert('RGB');d=ImageDraw.Draw(im);top=190
fb,tw=fit(d,"ASÍ QUEDA EL CONJUNTO",SER,46,800);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-30),(bx+bw,top-30),(bx+bw-20,top+34),(bx,top+34)],fill=G);ctext(d,top-24,"ASÍ QUEDA EL CONJUNTO",fb,(16,52,32))
bk=k.crop((895*S,0,1142*S,383*S));bk.thumbnail((480,700),Image.LANCZOS);im.paste(bk,(90,top+80),bk)
fr=k.crop((0,0,250*S,383*S));fr.thumbnail((300,460),Image.LANCZOS)
# detalle centrado en el logo
R=380;cx0,cy0=960*S,332*S;half=60*S
can=Image.new('RGBA',(2*half,2*half),(16,60,38,255));cr=k.crop((cx0-half,cy0-half,cx0+half,min(cy0+half,k.height)));can.alpha_composite(cr,(0,0))
cr=can.resize((R,R),Image.LANCZOS);m=Image.new('L',(R,R),0);ImageDraw.Draw(m).ellipse((0,0,R-1,R-1),fill=255);cr.putalpha(m)
cx,cy=800,top+330
ring=Image.new('RGBA',(R+16,R+16),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,R+15,R+15),fill=G);im.paste(ring,(cx-R//2-8,cy-R//2-8),ring);im.paste(cr,(cx-R//2,cy-R//2),cr)
d=ImageDraw.Draw(im);d.line([(250,top+668),(cx-R//2+40,cy+110)],fill=G,width=4);d.ellipse((166,top+636,254,top+724),outline=G,width=4)
ctext(d,cy+R//2+30,"ATRÁS, EN EL PANTALÓN",f(SER,36),C,cx=cx)
d=ImageDraw.Draw(im)
ctext(d,top+880,"Fantoche se suma a Martona United",f(ITA,40),G)
footer(im,"¡Vamos Martona!");im.save('fan/conjunto-fantoche.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('fan/prev2.jpg')
