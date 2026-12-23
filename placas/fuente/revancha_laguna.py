# uso: python3 revancha_laguna.py "Sábado 26/12 · Cancha 7" "Estar en cancha 16:30 hs" salida.jpg
# F: carpeta con NSJP.ttf (Noto Serif JP variable) y Lora-Italic.ttf (Lora Italic variable), de Google Fonts
import sys,os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=os.path.dirname(os.path.abspath(__file__))+'/';F=os.environ.get('PLACA_FONTS',S+'fonts')+'/'
W,H=1080,1350;G=(242,194,48);C=(246,238,220);V=(188,211,194);DK=(16,52,32)
fecha,sub,out=sys.argv[1:4]
def SER(s):
    x=ImageFont.truetype(F+'NSJP.ttf',s);x.set_variation_by_name('Black');return x
def ITA(s): return ImageFont.truetype(F+'Lora-Italic.ttf',s)
im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
for y in range(H):
    t=abs(y-H*.45)/H;d.line([(0,y),(W,y)],fill=(int(18-10*t),int(66-30*t),int(44-20*t)))
def tx(y,s,fo,fill,cx=W//2): # y = centro vertical de las letras
    b=d.textbbox((0,0),s,font=fo,anchor='ls');cap=d.textbbox((0,0),'H',font=fo,anchor='ls')
    d.text((cx-(b[0]+b[2])/2,y-(cap[1]+cap[3])/2),s,font=fo,fill=fill,anchor='ls');return b[2]-b[0]
def flo(p,cx,cy,mw,mh):
    lg=Image.open(S+'logos/'+p).convert('RGBA');lg.thumbnail((mw,mh),Image.LANCZOS)
    sh=Image.new('RGBA',lg.size,(0,0,0,0));sh.putalpha(lg.split()[3].point(lambda v:v//2));sh=sh.filter(ImageFilter.GaussianBlur(5))
    x=int(cx-lg.width/2);y=int(cy-lg.height/2);im.paste(sh,(x+3,y+6),sh);im.paste(lg,(x,y),lg)
def crest(size,cx,cy):
    c=Image.open(S+'logos/crest.png').convert('RGBA');c.thumbnail((size,size),Image.LANCZOS);im.paste(c,(cx-c.width//2,cy-c.height//2),c)
# encabezado
crest(104,282,76);d.text((350,52+42),"MARTONA UNITED",font=SER(44),fill=C,anchor='ls')
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(815,78),(990,78)],fill=G,width=5)
# recuadro
top=212;ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((70,top,1010,870),30,fill=(10,46,30,245),outline=G,width=4);im.paste(ov,(0,0),ov);d=ImageDraw.Draw(im)
fb=SER(76);bw=int(d.textlength("LA REVANCHA",font=fb))+110;bx=(W-bw)//2
d.polygon([(bx+28,top-50),(bx+bw,top-50),(bx+bw-28,top+50),(bx,top+50)],fill=G);tx(top,"LA REVANCHA",fb,DK)
cy=440;crest(290,265,cy)
SS=4;m=Image.new('L',(280*SS,280*SS),0);ImageDraw.Draw(m).ellipse((0,0,280*SS-1,280*SS-1),fill=255);m=m.resize((280,280),Image.LANCZOS)
disc=Image.new('RGB',(280,280),(246,243,236));rv=Image.open(S+'la/laguna.jpg').convert('RGB').resize((236,236),Image.LANCZOS)
mk=Image.new('L',(236,236),0);ImageDraw.Draw(mk).ellipse((3,3,232,232),fill=255);mk=mk.filter(ImageFilter.GaussianBlur(2));disc.paste(rv,(22,22),mk);im.paste(disc,(815-140,cy-140),m)
tx(cy,"VS",SER(110),C)
tx(614,"MARTONA UNITED",SER(30),V,265);tx(614,"LAGUNA AZUL",SER(30),V,815)
s=62
while d.textlength(fecha,font=SER(s))>840:s-=2
tx(694,fecha,SER(s),C)
if sub:tx(756,sub,ITA(40),G)
# ida
d.line([(300,797),(780,797)],fill=(48,92,68),width=2)
tx(832,"La ida: 0-0 · Sábado 19/12",ITA(32),V)
# sponsors (NP se bajó)
tx(918,"NOS BANCAN",ITA(26),V)
flo('theone-crema.png',W/2-140,1004,540,84);flo('drmaya-pleno.png',W/2+320,1002,220,136)
row=[('b-fp.png',168,72),('b-nr.png',168,72),('sp-c.png',76,76),('b-mia.png',168,72)]
x=W/2-(sum(r[1] for r in row)+56*3)/2
for k,mw,mh in row: flo(k,x+mw/2,1148,mw,mh);x+=mw+56
d.rectangle((0,H-112,W,H),fill=(10,46,30));d.line([(60,H-56),(230,H-56)],fill=G,width=4);d.line([(W-230,H-56),(W-60,H-56)],fill=G,width=4)
tx(H-56,"¡Vamos Martona!",ITA(48),C)
im.save(out,quality=93,subsampling=0)
