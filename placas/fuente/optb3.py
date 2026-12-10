exec(open('opts.py').read().split('HDR=(')[0])
HDR=("UNITED ES FAMILIA","25 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027")
im=bg();header(im,None,HDR[1],HDR[2],off=120)
rowsB=[kids[0:9],kids[9:17],kids[17:25]];hs=[180,192,204];y=340;ys=[y,y+186,y+186+198]
for ri,row in enumerate(rowsB):
    n=len(row);step=(W-60)/n
    for i,(nm,nu,k) in enumerate(row):
        sh=sized(nm,nu,k,hs[ri]);cx=30+step*(i+.5);put(im,sh,cx-sh.width/2,ys[ri])
gx=18;top=ys[2]+hs[2]+62
d=ImageDraw.Draw(im);ctext(d,top-4,"NOS BANCAN",f(ITA,24),(188,211,194));top+=30
w1,w2,h1=440,300,84;x0=(W-(w1+gx+w2))//2
tile(im,x0,top,w1,h1,'theone');tile(im,x0+w1+gx,top,w2,h1,'drmaya')
y=top+h1+10;h2=58;w3=148;x0=(W-(5*w3+4*gx))//2
for i,k in enumerate(['fp','nr','sp','mia','np']): tile(im,x0+i*(w3+gx),y,w3,h2,k)
y2=y+h2
print('fin sponsors',y2,'footer',H-112)
footer(im,"¡United es familia!");im.save('united-es-familia-B2.jpg',quality=90)
