exec(open('backdrop2.py').read().split("im=bg();d=ImageDraw.Draw(im);G=")[0])
G=(242,194,48);C=(246,238,220);M=(188,211,194);DK=(16,52,32)
im=Image.open('plantilla-base.jpg').convert('RGB');top=196
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,top+700),30,fill=(10,46,30,245),outline=G,width=4);im.paste(ov,(0,0),ov)
d=ImageDraw.Draw(im)
fb,tw=fit(d,"AMISTOSO DE ENTRENAMIENTO",SER,42,640);bw=tw+80;bx=(W-bw)//2;d.polygon([(bx+20,top-30),(bx+bw,top-30),(bx+bw-20,top+34),(bx,top+34)],fill=G);ctext(d,top-24,"AMISTOSO DE ENTRENAMIENTO",fb,DK)
K='/home/claude/martona-one/kits/nobg/'
def shirt(fn,cx,cy,h):
    s=Image.open(K+fn).convert('RGBA');s=s.crop(s.getbbox());r=h/s.height;s=s.resize((int(s.width*r),h),Image.LANCZOS);im.paste(s,(int(cx-s.width/2),int(cy-h/2)),s)
from fig import figura
fa=figura('titular',1,(233,190,158),(60,40,25),(20,90,45),0);fb_=figura('suplente',-1,(176,124,88),(25,20,18),(20,90,45),0)
FH=400
def put(f,x0):
    r=FH/f.height;g=f.resize((int(f.width*r),FH),Image.LANCZOS);im.paste(g,(int(x0),top+92),g);return g.width
wa=int(fa.width*FH/fa.height);wb=int(fb_.width*FH/fb_.height);gap=10
x0=(W-(wa+wb+gap))//2;put(fa,x0);put(fb_,x0+wa+gap)
d=ImageDraw.Draw(im)
ctext(d,top+52,"¿QUIÉN ES QUIÉN?",f(ITA,34),G)
ctext(d,top+500,"UNITED  vs  UNITED",f(SER,68),C)
ctext(d,top+580,"Sábado 19 · 15:00 hs",f(SER,52),C)
ctext(d,top+642,"Titulares vs Suplentes · a entrenar",f(ITA,32),G)
ctext(d,top+735,"NOS BANCAN",f(ITA,26),M)
wall1(im,top+772)
footer(im,"¡Vamos Martona!");im.save('uvu/united-vs-united.jpg',quality=90)
p=im.copy();p.thumbnail((540,700));p.save('uvu/prev.jpg')
