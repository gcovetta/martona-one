from PIL import Image, ImageDraw, ImageFilter
def people(im,top):
    W,H=im.size
    lay=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(lay)
    def person(cx,base,s,skin):
        # shoulders/torso
        d.rounded_rectangle((cx-58*s,base-120*s,cx+58*s,base+80*s),int(46*s),fill=(240,240,234,255))
        d.polygon([(cx-22*s,base-122*s),(cx+22*s,base-122*s),(cx,base-96*s)],fill=(26,104,60,255))  # collar
        d.line([(cx-58*s,base-60*s),(cx-58*s,base+40*s)],fill=(26,104,60,255),width=int(6*s))
        d.line([(cx+58*s,base-60*s),(cx+58*s,base+40*s)],fill=(26,104,60,255),width=int(6*s))
        d.rectangle((cx-13*s,base-140*s,cx+13*s,base-116*s),fill=skin)  # neck
        d.ellipse((cx-30*s,base-205*s,cx+30*s,base-130*s),fill=skin)
        d.chord((cx-31*s,base-210*s,cx+31*s,base-150*s),180,360,fill=(45,35,30,255))  # hair
    skins=[(214,176,140,255),(190,150,115,255),(226,190,160,255),(170,128,96,255)]
    for i in range(7): person(150+i*130,top+230,0.9,skins[i%4])
    for i in range(6): person(215+i*130,top+380,1.0,skins[(i+2)%4])
    sh=lay.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*0.55));shadow=Image.new('RGBA',(W,H),(0,0,0,255));shadow.putalpha(sh)
    im.paste(shadow,(0,14),shadow);im.paste(lay,(0,0),lay)
