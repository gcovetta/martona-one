# uso: resultado_laguna_5_0.py <repo>/placas/fuente/ <carpeta fuentes>/ <foto> <salida.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
S,F,foto,out=sys.argv[1:5]
W,H=1080,1350;G=(242,194,48);C=(246,238,220);V=(188,211,194);SS=4
def SER(s):
    x=ImageFont.truetype(F+'NSJP.ttf',s);x.set_variation_by_name('Black');return x
def ITA(s): return ImageFont.truetype(F+'Lora-Italic.ttf',s)
im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
for y in range(H):
    t=abs(y-H*.45)/H;d.line([(0,y),(W,y)],fill=(int(18-10*t),int(66-30*t),int(44-20*t)))
def tx(y,s,fo,fill,cx=W/2): # y = centro vertical de las mayusculas
    b=d.textbbox((0,0),s,font=fo,anchor='ls');cap=d.textbbox((0,0),'H',font=fo,anchor='ls')
    d.text((cx-(b[0]+b[2])/2,y-(cap[1]+cap[3])/2),s,font=fo,fill=fill,anchor='ls')
def flo(p,cx,cy,mw,mh):
    lg=Image.open(S+'logos/'+p).convert('RGBA');lg.thumbnail((mw,mh),Image.LANCZOS)
    sh=Image.new('RGBA',lg.size,(0,0,0,0));sh.putalpha(lg.split()[3].point(lambda v:v//2));sh=sh.filter(ImageFilter.GaussianBlur(5))
    x=int(cx-lg.width/2);y=int(cy-lg.height/2);im.paste(sh,(x+3,y+6),sh);im.paste(lg,(x,y),lg)
def crest(size,cx,cy):
    c=Image.open(S+'logos/crest.png').convert('RGBA');c.thumbnail((size,size),Image.LANCZOS);im.paste(c,(cx-c.width//2,cy-c.height//2),c)
def mask(w,h,r): # esquinas suaves
    m=Image.new('L',(w*SS,h*SS),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*SS-1,h*SS-1),r*SS,fill=255);return m.resize((w,h),Image.LANCZOS)
# encabezado
crest(104,282,76);d.text((350,94),"MARTONA UNITED",font=SER(44),fill=C,anchor='ls')
d.line([(90,78),(210,78)],fill=G,width=5);d.line([(815,78),(990,78)],fill=G,width=5)
# resultado
cy=255;crest(204,190,cy)
disc=Image.new('RGB',(204,204),(246,243,236));rv=Image.open(S+'la/laguna.jpg').convert('RGB').resize((172,172),Image.LANCZOS)
mk=Image.new('L',(172,172),0);ImageDraw.Draw(mk).ellipse((3,3,168,168),fill=255);disc.paste(rv,(16,16),mk.filter(ImageFilter.GaussianBlur(2)))
im.paste(disc,(890-102,cy-102),mask(204,204,102))
tx(236,"5 - 0",SER(150),C);tx(350,"¡GOLEADA!",SER(42),G)
# foto
ph=ImageOps.exif_transpose(Image.open(foto)).convert('RGB');k=ph.width/2000
X,Y,A=50,325,1810 # recorte en una foto de 2000 de ancho: x, y, ancho
ph=ph.crop((int(X*k),int(Y*k),int((X+A)*k),int((Y+A*440/940)*k))).resize((940,440),Image.LANCZOS)
im.paste(G,(66,391,1014,839),mask(948,448,30));im.paste(ph,(70,395),mask(940,440,26))
# goles
fo=SER(38);ball=Image.open(S+'logos/pelota.png').convert('RGBA');ball=ball.crop(ball.getbbox()).resize((42,42),Image.LANCZOS)
gol=[("Tutu",1),("Mati",1),("Gonza",2),("Ari",1)];gap=42
ws=[n*46+6+d.textlength(s,font=fo) for s,n in gol];x=(W-sum(ws)-gap*3)/2
for (s,n),w in zip(gol,ws):
    for i in range(n): im.paste(ball,(int(x+i*46),862),ball)
    cap=d.textbbox((0,0),'H',font=fo,anchor='ls');d.text((x+n*46+6,883-(cap[1]+cap[3])/2),s,font=fo,fill=C,anchor='ls');x+=w+gap
tx(928,"La revancha vs Laguna Azul · Sábado 26/12",ITA(28),V)
# sponsors
tx(971,"NOS BANCAN",ITA(24),V)
flo('theone-crema.png',W/2-140,1038,540,84);flo('drmaya-pleno.png',W/2+320,1036,220,136)
row=[('b-fp.png',168,72),('b-nr.png',168,72),('sp-c.png',76,76),('b-mia.png',168,72)]
x=W/2-(sum(r[1] for r in row)+56*3)/2
for p,mw,mh in row: flo(p,x+mw/2,1180,mw,mh);x+=mw+56
d.rectangle((0,H-112,W,H),fill=(10,46,30));d.line([(60,H-56),(230,H-56)],fill=G,width=4);d.line([(W-230,H-56),(W-60,H-56)],fill=G,width=4)
tx(H-56,"¡Vamos Martona!",ITA(48),C)
im.save(out,quality=93,subsampling=0)
