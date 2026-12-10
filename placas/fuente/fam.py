from PIL import Image, ImageDraw, ImageFont, ImageFilter
exec(open('mk.py').read().split('im=bg();header')[0].replace("from people import people",""))
R='/home/claude/martona-one/kits/nobg/'
CND='/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
KIT={'titular':(337,390,170,63,28,156,100,(15,90,50)),'suplente':(337,406,170,63,28,156,100,(239,227,194)),'arquero':(400,630,200,110,34,240,136,(251,248,255))}
kids=[('JUANI',4,'titular'),('AGUS',2,'titular'),('DANTE',5,'titular'),('MARGARITA',8,'titular'),('BENJA',67,'titular'),('AGUS',8,'titular'),('JOACO',7,'titular'),('',10,'titular'),('MATE',11,'titular'),('VESTI',11,'titular'),
('JAVI',11,'titular'),('SANTI',11,'titular'),('SANTI',13,'titular'),('FEDE',11,'titular'),('FACU',23,'titular'),('PATO',29,'titular'),('VITO',10,'titular'),('JOA',31,'titular'),('TATO',7,'titular'),('CAMILO',10,'titular'),
('AGUSTI',8,'suplente'),('JULIAN',10,'suplente'),('FACU',11,'suplente'),('JOACO',7,'suplente'),('LUCHI',23,'suplente'),('RENU',5,'suplente'),('CLARI',27,'suplente'),('VITO',10,'suplente'),('TURCO',29,'suplente'),('NICO',23,'arquero')]
def shirt(nm,nu,k):
    w,h,cx,ny,nfs,uy,ufs,col=KIT[k];im=Image.open(R+f'back-{k}.webp').convert('RGBA').resize((w,h));d=ImageDraw.Draw(im)
    fs=nfs if len(nm)<=9 else max(14,int(nfs*9/len(nm)));fn=ImageFont.truetype(CND,fs)
    b=d.textbbox((0,0),nm,font=fn);d.text((cx-(b[2]-b[0])/2-b[0],ny-(b[3]-b[1])-b[1]+2),nm,font=fn,fill=col)
    s=str(nu);fu=ImageFont.truetype(CND,int(ufs*(.92 if len(s)>1 else 1)));b=d.textbbox((0,0),s,font=fu);d.text((cx-(b[2]-b[0])/2-b[0],uy-(b[3]-b[1])-b[1]),s,font=fu,fill=col)
    return im
im=bg();header(im,"UNITED ES FAMILIA","25 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027");wall(im,460,6)
ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rectangle((0,450,W,H-112),fill=(10,46,30,222));im.paste(ov,(0,0),ov)
cols,rows=5,5;top=470;cw=W//cols;chh=(H-112-top-150)//rows
for i,(nm,nu,k) in enumerate(kids):
    r,c=divmod(i,cols);sh=shirt(nm,nu,k);th=int(chh*0.98) if k!='arquero' else int(chh*1.05)
    sh=sh.resize((int(sh.width*th/sh.height),th),Image.LANCZOS)
    if sh.width>cw-8: sh=sh.resize((cw-8,int(sh.height*(cw-8)/sh.width)),Image.LANCZOS)
    x=c*cw+(cw-sh.width)//2;y=top+r*chh+(chh-sh.height)//2
    s2=Image.new('RGBA',sh.size,(0,0,0,0));s2.putalpha(sh.split()[3].point(lambda v:int(v*.5)));s2=s2.filter(ImageFilter.GaussianBlur(6))
    im.paste(s2,(x+3,y+6),s2);im.paste(sh,(x,y),sh)
# franja de sponsors por aporte
y0=H-112-138;ImageDraw.Draw(im).rectangle((0,y0-6,W,H-112),fill=(10,46,30))
d=ImageDraw.Draw(im);ctext(d,y0,"NOS BANCAN",f(ITA,22),(188,211,194))
tile(im,30,y0+34,330,92,'theone');tile(im,375,y0+34,200,92,'drmaya')
x=590
for k in ['fp','nr','sp','mia','np']:
    tile(im,x,y0+44,86,72,k);x+=94
footer(im,"¡United es familia!");im.save('united-es-familia.jpg',quality=90)
