from PIL import Image, ImageDraw
K='/home/claude/martona-one/kits/nobg/'
def figura(kit,dir_,skin,hair,sock,shade):
    k=Image.open(K+'kit-'+kit+'.webp').convert('RGBA');k=k.crop((0,0,300,k.height));k=k.crop(k.getbbox())
    k=k.resize((k.width*2,k.height*2),Image.LANCZOS)  # ~494x762
    W,H=1100,1200;c=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(c)
    kx=(W-k.width)//2;ky=250
    sh=tuple(max(0,v-35) for v in skin)
    # piernas
    for lx in (kx+120,kx+k.width-200):
        d.rounded_rectangle((lx,ky+k.height-40,lx+80,ky+k.height+120),30,fill=skin)
        d.rounded_rectangle((lx-4,ky+k.height+70,lx+84,ky+k.height+180),20,fill=sock)
        d.rounded_rectangle((lx-14,ky+k.height+170,lx+100,ky+k.height+215),22,fill=(25,25,25))
    # brazo colgando (lado opuesto al que señala)
    if dir_>0: sx=kx+22
    else: sx=kx+k.width-22
    d.line([(sx,ky+250),(sx-dir_*25,ky+470)],fill=skin,width=52);d.ellipse((sx-dir_*25-36,ky+440,sx-dir_*25+36,ky+512),fill=skin)
    # cuello y cabeza
    cx=kx+k.width//2
    d.rounded_rectangle((cx-38,ky-60,cx+38,ky+40),18,fill=sh)
    hx,hy,r=cx,ky-150,118
    d.ellipse((hx-r-14,hy-12,hx-r+20,hy+44),fill=skin);d.ellipse((hx+r-20,hy-12,hx+r+14,hy+44),fill=skin)  # orejas
    d.ellipse((hx-r,hy-r,hx+r,hy+r+14),fill=skin)
    d.chord((hx-r-8,hy-r-18,hx+r+8,hy+30),180,360,fill=hair);d.ellipse((hx-r-6,hy-60,hx-r+22,hy+10),fill=hair);d.ellipse((hx+r-22,hy-60,hx+r+6,hy+10),fill=hair)
    ex=hx+dir_*18
    for e in (-38,38):
        d.ellipse((ex+e-11,hy+8,ex+e+11,hy+32),fill=(30,30,30))
        d.line([(ex+e-24,hy-22+(6 if e*dir_<0 else 0)),(ex+e+24,hy-22+(0 if e*dir_<0 else 6))],fill=(40,30,25),width=9)
    d.line([(ex-12,hy+52),(ex+dir_*10,hy+70),(ex-12,hy+74)],fill=sh,width=7)  # nariz
    d.ellipse((ex-14,hy+74,ex+14,hy+104),fill=(110,40,40))  # boca de sorpresa
    # remera encima
    c.alpha_composite(k,(kx,ky))
    d=ImageDraw.Draw(c)
    # brazo que señala
    if dir_>0: ax,ay=kx+k.width-30,ky+250
    else: ax,ay=kx+30,ky+250
    ex2=ax+dir_*250
    d.line([(ax,ay),(ex2,ay-10)],fill=skin,width=56)
    fx=ex2;d.rounded_rectangle((fx-40,ay-50,fx+40,ay+30),26,fill=skin)
    d.rounded_rectangle((fx+dir_*20-(0 if dir_>0 else 110),ay-46,fx+dir_*20+(110 if dir_>0 else 0),ay-18),14,fill=skin)  # índice
    d.line([(fx-30,ay+5),(fx+30,ay+5)],fill=sh,width=5)
    return c.crop(c.getbbox())
if __name__=='__main__':
    a=figura('titular',1,(233,190,158),(60,40,25),(20,90,45),0)
    b=figura('suplente',-1,(176,124,88),(25,20,18),(20,90,45),0)
    t=Image.new('RGBA',(a.width+b.width+40,max(a.height,b.height)),(16,60,38,255));t.alpha_composite(a,(0,t.height-a.height));t.alpha_composite(b,(a.width+40,t.height-b.height))
    t.thumbnail((900,600));t.save('uvu/figs.png')
