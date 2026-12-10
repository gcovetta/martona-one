import math
exec(open('fam.py').read().split('im=bg();header(im,"UNITED')[0])
def wall2(im,top,rows,dim=0):
    # pared tipo conferencia: The One ocupa 2 columnas, más apariciones de Dr. Maya
    pat=[[('theone',2),('drmaya',1),('crest',1)],[('fp',1),('nr',1),('theone',2)],[('drmaya',1),('theone',2),('sp',1)],[('mia',1),('crest',1),('drmaya',1),('np',1)],[('theone',2),('fp',1),('drmaya',1)],[('nr',1),('sp',1),('theone',2)]]
    w,h=228,92;gx=(W-4*w)//5
    for r in range(rows):
        c=0
        for k,sp in pat[r%len(pat)]:
            x=gx+c*(w+gx);ww=w*sp+gx*(sp-1);tile(im,x,top+r*(h+18),ww,h,k);c+=sp
    if dim:
        ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rectangle((0,top-10,W,top+rows*(h+18)),fill=(10,46,30,dim));im.paste(ov,(0,0),ov)
def put(im,sh,x,y,rot=0,shadow=True):
    if rot: sh=sh.rotate(rot,resample=Image.BICUBIC,expand=True)
    if shadow:
        s2=Image.new('RGBA',sh.size,(0,0,0,0));s2.putalpha(sh.split()[3].point(lambda v:int(v*.55)));s2=s2.filter(ImageFilter.GaussianBlur(6));im.paste(s2,(int(x)+4,int(y)+8),s2)
    im.paste(sh,(int(x),int(y)),sh)
def sized(nm,nu,k,hh):
    sh=shirt(nm,nu,k);hh=int(hh*(1.08 if k=='arquero' else 1));return sh.resize((int(sh.width*hh/sh.height),hh),Image.LANCZOS)
def fade(im,y0,y1):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    for y in range(y0,y1):d.line([(0,y),(W,y)],fill=(10,46,30,int(235*(y-y0)/(y1-y0))))
    d.rectangle((0,y1,W,H),fill=(10,46,30,235));im.paste(ov,(0,0),ov)
HDR=("UNITED ES FAMILIA","25 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027")
# ---- A: tendedero
im=bg();header(im,*HDR);wall2(im,452,4)
fade(im,770,860);d=ImageDraw.Draw(im)
rowsA=[kids[:13],kids[13:]]
for ri,row in enumerate(rowsA):
    y=880+ri*190;n=len(row);sp=(W-60)/n
    pts=[(30+i*(W-60)/40, y+28*math.sin(math.pi*i/40)) for i in range(41)]
    d.line(pts,fill=(225,214,190),width=3)
    for i,(nm,nu,k) in enumerate(row):
        cx=30+sp*(i+.5);cy=y+28*math.sin(math.pi*(cx-30)/(W-60))
        sh=sized(nm,nu,k,150);put(im,sh,cx-sh.width/2,cy-4,rot=(-4 if i%2 else 4))
        d.rounded_rectangle((cx-4,cy-14,cx+4,cy+10),2,fill=(242,194,48))
footer(im,"¡United es familia!");im.save('opcion-A-tendedero.jpg',quality=90)
# ---- B: tribuna / foto de familia
im=bg();header(im,*HDR);wall2(im,452,5)
fade(im,800,900)
rowsB=[kids[0:9],kids[9:17],kids[17:25]];hs=[150,165,180];ys=[820,920,1030]
for ri,row in enumerate(rowsB):
    n=len(row);step=(W-80)/n
    for i,(nm,nu,k) in enumerate(row):
        sh=sized(nm,nu,k,hs[ri]);cx=40+step*(i+.5)+(step/2 if ri==1 else 0)*0
        put(im,sh,cx-sh.width/2,ys[ri])
footer(im,"¡United es familia!");im.save('opcion-B-tribuna.jpg',quality=90)
# ---- C: arco alrededor del escudo
im=bg();header(im,*HDR);wall2(im,452,4);fade(im,760,850)
cr=L['crest'].copy();cr.thumbnail((210,210));cx0,cy0=W//2,1125;put(im,cr,cx0-cr.width/2,cy0-cr.height/2)
for row,rad,hh,a0,a1 in [(kids[:14],430,118,190,350),(kids[14:],285,118,200,340)]:
    n=len(row)
    for i,(nm,nu,k) in enumerate(row):
        a=math.radians(a0+(a1-a0)*i/(n-1));x=cx0+rad*math.cos(a);y=cy0+rad*0.72*math.sin(a)
        sh=sized(nm,nu,k,hh);put(im,sh,x-sh.width/2,y-sh.height/2)
footer(im,"¡United es familia!");im.save('opcion-C-arco.jpg',quality=90)
