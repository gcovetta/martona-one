import cairocffi as cairo, math, random
W,H=960,600
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
random.seed(4)
# brasas / glow
g=cairo.RadialGradient(W/2,H-40,20,W/2,H-40,460)
g.add_color_stop_rgba(0,1,.55,.1,.85);g.add_color_stop_rgba(.45,.95,.3,.05,.35);g.add_color_stop_rgba(1,.6,.1,0,0)
c.set_source(g);c.rectangle(0,0,W,H);c.fill()
# brasas
for i in range(70):
    x=random.uniform(90,W-90);y=random.uniform(H-95,H-25);r=random.uniform(10,26)
    gg=cairo.RadialGradient(x,y,1,x,y,r);gg.add_color_stop_rgba(0,1,.75,.25,1);gg.add_color_stop_rgba(.5,.9,.3,.05,.9);gg.add_color_stop_rgba(1,.25,.06,.02,.9)
    c.set_source(gg);c.arc(x,y,r,0,2*math.pi);c.fill()
# parrilla (barras)
for i in range(13):
    y=150+i*28
    c.set_source_rgba(.12,.12,.12,1);c.set_line_width(7);c.move_to(40,y);c.line_to(W-40,y);c.stroke()
    c.set_source_rgba(.55,.55,.55,.6);c.set_line_width(2);c.move_to(40,y-2);c.line_to(W-40,y-2);c.stroke()
c.set_source_rgba(.1,.1,.1,1);c.set_line_width(12);c.rectangle(40,130,W-80,370);c.stroke()
# costillar: forma
def slab():
    c.new_path();c.move_to(130,215)
    c.curve_to(300,165,650,160,840,205)
    c.curve_to(870,280,865,370,830,430)
    c.curve_to(640,465,320,470,140,440)
    c.curve_to(105,360,105,280,130,215);c.close_path()
# sombra
c.save();c.translate(10,16);slab();c.set_source_rgba(0,0,0,.45);c.fill();c.restore()
slab();lg=cairo.LinearGradient(0,170,0,470)
lg.add_color_stop_rgb(0,.55,.22,.08);lg.add_color_stop_rgb(.35,.72,.33,.12);lg.add_color_stop_rgb(.7,.58,.24,.08);lg.add_color_stop_rgb(1,.32,.11,.04)
c.set_source(lg);c.fill_preserve()
c.save();c.clip()
# costillas (bandas claras/oscuras verticales)
n=8
for i in range(n):
    x=170+i*(640/(n-1))
    bg=cairo.LinearGradient(x-34,0,x+34,0)
    bg.add_color_stop_rgba(0,.3,.1,.03,0);bg.add_color_stop_rgba(.5,.95,.6,.3,.28);bg.add_color_stop_rgba(1,.3,.1,.03,0)
    c.set_source(bg);c.rectangle(x-34,150,68,340);c.fill()
    c.set_source_rgba(.25,.08,.02,.55);c.set_line_width(5);c.move_to(x+40,170);c.curve_to(x+44,280,x+40,380,x+38,470);c.stroke()
# marcas de parrilla (diagonales quemadas)
for i in range(-4,14):
    x=100+i*70
    c.set_source_rgba(.13,.05,.02,.75);c.set_line_width(14);c.move_to(x,160);c.line_to(x+180,480);c.stroke()
# brillo de grasa
hl=cairo.RadialGradient(470,250,10,470,250,300);hl.add_color_stop_rgba(0,1,.85,.55,.35);hl.add_color_stop_rgba(1,1,.85,.55,0)
c.set_source(hl);c.rectangle(0,0,W,H);c.fill()
# textura
for i in range(900):
    x=random.uniform(110,870);y=random.uniform(160,470)
    c.set_source_rgba(random.choice([(1,.8,.5,.18),(.15,.05,.02,.25)]) [0],0,0,0)
c.restore()
for i in range(600):
    x=random.uniform(140,840);y=random.uniform(200,440);r=random.uniform(1,3)
    c.set_source_rgba(*(random.choice([(1,.82,.55,.25),(.12,.04,.01,.35)])));c.arc(x,y,r,0,2*math.pi);c.fill()
# huesos asomando arriba
for i in range(n):
    x=170+i*(640/(n-1))+6;top=200-8*math.sin(i/(n-1)*math.pi)
    c.save();c.translate(x,top)
    c.set_source_rgba(0,0,0,.35);c.arc(4,-18,17,0,2*math.pi);c.fill()
    bg=cairo.LinearGradient(-16,0,16,0);bg.add_color_stop_rgb(0,.82,.74,.6);bg.add_color_stop_rgb(.5,.98,.94,.84);bg.add_color_stop_rgb(1,.78,.68,.52)
    c.set_source(bg);c.new_path();c.arc(0,-22,16,0,2*math.pi);c.fill()
    c.rectangle(-12,-22,24,30);c.fill()
    c.set_source_rgba(.55,.4,.25,.6);c.set_line_width(2);c.arc(0,-22,10,math.pi*1.1,math.pi*1.9);c.stroke()
    c.restore()
# borde del costillar
slab();c.set_source_rgba(.2,.06,.02,.8);c.set_line_width(4);c.stroke()
# humo
for i in range(5):
    x=260+i*120
    c.set_source_rgba(1,1,1,.07);c.set_line_width(18);c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x,150);c.curve_to(x-40,110,x+40,70,x-10,20);c.stroke()
s.write_to_png('costillar.png')
