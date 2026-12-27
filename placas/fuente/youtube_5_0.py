# uso: youtube_5_0.py <repo>/placas/fuente/ <carpeta fuentes>/ <foto> <salida.jpg>   (1920x1080)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
S,F,foto,out=sys.argv[1:5]
K=1.5;W,H=1920,1080;G=(242,194,48);C=(246,238,220);BG=(10,44,29)
z=lambda v:int(round(v*K))
def SER(s):
    x=ImageFont.truetype(F+'NSJP.ttf',z(s));x.set_variation_by_name('Black');return x
ITA=lambda s:ImageFont.truetype(F+'Lora-Italic.ttf',z(s))
# foto a todo el ancho: el titulo va sobre el cielo y no tapa a nadie
ph=ImageOps.exif_transpose(Image.open(foto)).convert('RGB');k=ph.width/2000
X,Y,A=30,56,1910
im=ph.crop((int(X*k),int(Y*k),int((X+A)*k),int((Y+A*9/16)*k))).resize((W,H),Image.LANCZOS)
g=Image.new('L',(1,H));T0,T1=z(175),z(285)
for y in range(H):
    t=min(1,max(0,(y-T0)/(T1-T0)));g.putpixel((0,y),int(255*(1-t*t*(3-2*t))))
im.paste(Image.new('RGB',(W,H),BG),(0,0),g.resize((W,H)))
def box(s,fo): return ImageDraw.Draw(im).textbbox((0,0),s,font=fo,anchor='ls')
def tx(x,y,s,fo,fill,o=4): # x izquierda real, y linea de base, con sombra
    global im
    b=box(s,fo);m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((z(x)-b[0]+z(o)*.8,z(y)+z(o)),s,font=fo,fill=210,anchor='ls')
    im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(z(2))))
    ImageDraw.Draw(im).text((z(x)-b[0],z(y)),s,font=fo,fill=fill,anchor='ls');return (b[2]-b[0])/K
c=Image.open(S+'logos/crest.png').convert('RGBA').resize((z(232),z(232)),Image.LANCZOS);im.paste(c,(z(18),z(10)),c)
tx(268,108,"MARTONA",SER(100),G);tx(268,208,"UNITED",SER(100),G)
fs=SER(232);b=box("5-0",fs);w=(b[2]-b[0])/K;sx=1280-34-w;tx(sx,190,"5-0",fs,C,6)
# rival, bien chico
r=z(50);d=Image.new('RGB',(r*4,r*4),(246,243,236));rv=Image.open(S+'la/laguna.jpg').convert('RGB').resize((int(r*3.4),)*2,Image.LANCZOS);d.paste(rv,(int(r*.3),)*2);d=d.resize((r,r),Image.LANCZOS)
m=Image.new('L',(r*4,r*4),0);ImageDraw.Draw(m).ellipse((0,0,r*4-1,r*4-1),fill=255)
fi=ITA(31);b=box("vs Laguna Azul",fi);tw=(b[2]-b[0])/K;x0=sx+(w-tw-60)/2
im.paste(d,(z(x0),z(204)),m.resize((r,r),Image.LANCZOS));tx(x0+60,239,"vs Laguna Azul",fi,C,2)
im.save(out,quality=92,subsampling=0);print(im.size,sx,w)
