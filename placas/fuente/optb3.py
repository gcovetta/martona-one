exec(open('opts.py').read().split('HDR=(')[0])
HDR=("UNITED ES FAMILIA","25 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027")
im=bg();header(im,None,HDR[1],HDR[2],off=120)
rowsB=[kids[0:9],kids[9:17],kids[17:25]];hs=[180,192,204];y=340;ys=[y,y+186,y+186+198]
for ri,row in enumerate(rowsB):
    n=len(row);step=(W-60)/n
    for i,(nm,nu,k) in enumerate(row):
        sh=sized(nm,nu,k,hs[ri]);cx=30+step*(i+.5);put(im,sh,cx-sh.width/2,ys[ri])
gx=24;w=(W-5*gx)/4;top=ys[2]+hs[2]+26
d=ImageDraw.Draw(im);ctext(d,top-4,"NOS BANCAN",f(ITA,24),(188,211,194));top+=30
tile(im,int(W*.18),top,int(W*.64),70,"theone")
y=top+70+9;h=74
ww=int(w*.82);g2=18;x0=(W-(2*ww+g2+ww+g2+ww))//2;tile(im,x0,y,2*ww+g2,h,'drmaya');tile(im,x0+2*ww+2*g2,y,ww,h,'fp');tile(im,x0+3*ww+3*g2,y,ww,h,'nr')
y+=h+9;h2=54;w3=int(w*.72);x0=int((W-(3*w3+2*gx))/2)
for i,k in enumerate(['sp','mia','np']): tile(im,x0+i*(w3+gx),y,w3,h2,k)
print('fin sponsors',y+h2,'footer',H-112)
footer(im,"¡United es familia!");im.save('united-es-familia-B2.jpg',quality=90)
