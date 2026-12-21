exec(open('opts.py').read().split('HDR=(')[0])
HDR=("UNITED ES FAMILIA","25 CAMISETAS DE LOS CHICOS","Las camisetas de los hijos del plantel · Temporada 2027")
im=bg();header(im,*HDR)
gx=24;w=(W-5*gx)/4;top=452
tile(im,gx,top,W-2*gx,104,'theone')
y=top+104+14;h=112
tile(im,gx,y,int(2*w+gx),h,'drmaya');tile(im,int(gx+2*(w+gx)),y,int(w),h,'fp');tile(im,int(gx+3*(w+gx)),y,int(w),h,'nr')
y+=h+14;h2=74;w3=int(w);x0=int((W-(3*w3+2*gx))/2)
for i,k in enumerate(['sp','mia','np']): tile(im,x0+i*(w3+gx),y,w3,h2,k)
fade(im,y+h2+6,y+h2+60)
rowsB=[kids[0:9],kids[9:17],kids[17:25]];hs=[140,150,160];ys=[y+h2+18,y+h2+18+146,y+h2+18+146+156]
for ri,row in enumerate(rowsB):
    n=len(row);step=(W-60)/n
    for i,(nm,nu,k) in enumerate(row):
        sh=sized(nm,nu,k,hs[ri]);cx=30+step*(i+.5);put(im,sh,cx-sh.width/2,ys[ri])
footer(im,"¡United es familia!");im.save('united-es-familia-B.jpg',quality=90);print(ys)
