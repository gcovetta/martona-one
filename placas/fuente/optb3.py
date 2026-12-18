exec(open('opts.py').read().split('HDR=(')[0])
HDR=("UNITED ES FAMILIA","30 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027")
im=bg();header(im,None,HDR[1],HDR[2],off=120)
rowsB=[kids[0:10],kids[10:20],kids[20:30]];hs=[180,192,204];y=340;ys=[y,y+186,y+186+198]
for ri,row in enumerate(rowsB):
    n=len(row);step=(W-60)/n
    for i,(nm,nu,k) in enumerate(row):
        sh=sized(nm,nu,k,hs[ri]);cx=30+step*(i+.5);put(im,sh,cx-sh.width/2,ys[ri])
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
top=ys[2]+hs[2]+30
d=ImageDraw.Draw(im);ctext(d,top,"NOS BANCAN",f(ITA,24),(188,211,194))
y2=wall1(im,top+20)
print('fin sponsors',y2,'footer',H-112)
footer(im,"¡United es familia!");im.save('united-es-familia-B2.jpg',quality=90)
