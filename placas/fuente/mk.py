from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys; sys.path.insert(0,'/tmp/bd'); from people import people
W,H=1080,1350
SER='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc';ITA='/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
f=lambda p,s:ImageFont.truetype(p,s)
L={k:Image.open(f'logos/{k}.png').convert('RGBA') for k in ['theone','drmaya','nr','mia','fp','sp','crest','np']}
def bg():
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=abs(y-H*0.45)/H; d.line([(0,y),(W,y)],fill=(int(18-10*t),int(66-30*t),int(44-20*t)))
    return im
def tile(im,x,y,w,h,key):
    sh=Image.new('RGBA',(w+30,h+30),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((15,18,w+15,h+18),12,fill=(0,0,0,90));sh=sh.filter(ImageFilter.GaussianBlur(7));im.paste(sh,(x-15,y-15),sh)
    t=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(t).rounded_rectangle((0,0,w-1,h-1),12,fill=(246,243,236));im.paste(t,(x,y),t)
    sc={'drmaya':.92,'np':.9,'sp':.86}.get(key,.74);lg=L[key].copy();lg.thumbnail((int(w*.78),int(h*sc)),Image.LANCZOS);im.paste(lg,(x+(w-lg.width)//2,y+(h-lg.height)//2),lg)
def ctext(d,y,txt,font,fill,cx=W//2):
    b=d.textbbox((0,0),txt,font=font);d.text((cx-(b[2]-b[0])//2-b[0],y),txt,font=font,fill=fill)
def fit(d,txt,path,size,maxw):
    while size>20:
        fn=f(path,size);b=d.textbbox((0,0),txt,font=fn)
        if b[2]-b[0]<=maxw:return fn,b[2]-b[0]
        size-=2
    return f(path,size),0
def header(im,title,band,sub,off=0):
    d=ImageDraw.Draw(im);G=(242,194,48);C=(246,238,220)
    cr=L['crest'].copy();cr.thumbnail((104,104));im.paste(cr,(230,24),cr)
    d.text((350,52),"MARTONA UNITED",font=f(SER,44),fill=C)
    d.line([(90,78),(210,78)],fill=G,width=5);d.line([(800,78),(990,78)],fill=G,width=5)
    if title:
        fn,_=fit(d,title,SER,104,980);ctext(d,128,title,fn,C)
    fb,tw=fit(d,band,SER,58,820);bw=tw+90;bh=92;bx=(W-bw)//2;by=272-off
    d.polygon([(bx+22,by),(bx+bw,by),(bx+bw-22,by+bh),(bx,by+bh)],fill=G);ctext(d,by+8,band,fb,(16,52,32))
    if bx-14>90:
        d.line([(70,by+46),(bx-14,by+46)],fill=G,width=5);d.line([(bx+bw+14,by+46),(W-70,by+46)],fill=G,width=5)
    fs,_=fit(d,sub,ITA,36,1000);ctext(d,388-off,sub,fs,C)
def wall(im,top,rows,cols=4):
    order=['theone','drmaya','theone','crest','fp','theone','nr','drmaya','sp','crest','theone','mia','drmaya','theone','np','fp','crest','nr','theone','drmaya','sp','mia','crest','np']
    w,h=226,96;gx=(W-cols*w)//(cols+1);i=0
    for r in range(rows):
        for c in range(cols): tile(im,gx+c*(w+gx),top+r*(h+22),w,h,order[i%len(order)]);i+=1
def footer(im,txt):
    d=ImageDraw.Draw(im);d.rectangle((0,H-112,W,H),fill=(10,46,30));G=(242,194,48)
    d.line([(60,H-56),(230,H-56)],fill=G,width=4);d.line([(W-230,H-56),(W-60,H-56)],fill=G,width=4);ctext(d,H-92,txt,f(ITA,48),(246,238,220))
im=bg();header(im,"PLANTEL 2027","SENIOR B · ADUES","Liga Intercountry · Temporada 2027");wall(im,460,6);people(im,740)
d=ImageDraw.Draw(im);ov=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(ov).rounded_rectangle((250,1180,830,1226),22,fill=(0,0,0,140));im.paste(ov,(0,0),ov);ctext(d,1186,"acá va la foto del equipo, recortada",f(ITA,28),(250,250,245))
footer(im,"¡Vamos Martona!");im.save('mock-equipo.jpg',quality=88)
c=Image.new('RGB',(W*2+40,H),(255,255,255));c.paste(im,(0,0));c.paste(Image.open('mock-resultado.jpg'),(W+40,0));c.thumbnail((1400,1000));c.save('both.jpg',quality=85)
