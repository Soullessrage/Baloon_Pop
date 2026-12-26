"""Procedural landscape, aircraft effects and balloon liveries."""
import math
from .skybound import ENEMIES, BOSSES

PALETTES = (
    ("#68b9ec", "#ffedc5", "#a5bad4", "#658bae"),
    ("#a797ef", "#ffcca9", "#bc91bc", "#826da5"),
    ("#409cc8", "#afffe5", "#74bebc", "#408398"),
    ("#5159a1", "#f5a6b3", "#926494", "#504575"),
    ("#24376b", "#94bdeb", "#567fa5", "#354569"),
)


def landscape(g):
    c, w, h = g.canvas, g._width, g._height
    stage = g.tier() - 1
    top, bottom, far, near = PALETTES[stage]
    for i in range(64):
        color = g._blend_color(top, bottom, i/63)
        c.create_rectangle(0, h*i/64, w, h*(i+1)/64+1, outline="",
                           fill=g._blend_color(color, "#495277", .55*g._storm_amount))
    for i in range(32):
        x = (i*139 - g._cloud_offset*.12) % w
        y = (i*i*37) % (h*.58)
        r = 1.6 + math.sin(i + g._world_time*2)
        c.create_line(x-r, y, x+r, y, fill="#fffade")
        c.create_line(x, y-r, x, y+r, fill="#fffade")
    x, y = w*.76, h*.29
    for r, tint in ((78, .18), (63, .35), (48, 1)):
        c.create_oval(x-r, y-r, x+r, y+r, outline="",
                      fill=g._blend_color(g._blend_color(top, bottom, .29), "#fff5cf", tint))
    for layer, color in enumerate((far, near)):
        pitch = 180 + layer*65
        scroll = g._cloud_offset*(.28 + layer*.51)
        for i in range(-1, int(w/pitch)+2):
            x = i*pitch - scroll % pitch
            peak = h*(.69 + layer*.15 + .07*math.sin((i+int(scroll/pitch))*4))
            c.create_polygon(x-pitch, h, x, peak, x+pitch, h, fill=color)
            c.create_polygon(x, peak, x+pitch, h, x+pitch*.26, h,
                             fill=g._blend_color(color, "#29375c", .23))
            s = (h-peak)*.23
            c.create_polygon(x-pitch*.23, peak+s, x, peak, x+pitch*.23, peak+s,
                             x+9, peak+s*.65, x-6, peak+s*1.1, fill="#e1edf8")
    for i in range(4):
        x = (i*337 - g._cloud_offset*1.6) % (w+150)-75
        y = h-48 + 10*math.sin(i*5)
        c.create_polygon(x-40,y, x+40,y, x+14,y+29, x-12,y+38, fill="#495073")
        c.create_oval(x-42,y-8,x+42,y+6,fill="#7acead",outline="")
        for j in (-18, 0, 15):
            c.create_polygon(x+j-10,y-4,x+j,y-32-abs(j),x+j+10,y-4,fill="#286978")


def decorate(g, b):
    c, x, y, r = g.canvas, b.x, b.y, b.radius
    c.create_arc(x-r+3,y-r+3,x+r-3,y+r-3,start=215,extent=107,style="arc",
                 outline=g._blend_color(b.color,"#242043",.35),width=max(2,r*.11))
    if b.kind in ENEMIES:
        spec = ENEMIES[b.kind]
        c.create_oval(x-10,y-9,x+10,y+10,fill="#273354",outline="#fcf4db")
        c.create_text(x,y,text=spec.mark,fill="#ffffff",font=("Courier New",10,"bold"))
        for i in range(b.health):
            left = x + (i-b.health/2)*7
            c.create_rectangle(left,y-r-7,left+5,y-r-3,fill="#fff5a7",outline="#484260")
    if b.indestructible:
        c.create_oval(x-r-4,y-r-4,x+r+4,y+r+4,outline="#fff78c",width=3)


def regalia(g, b):
    c, x, y, r = g.canvas, b.x, b.y, b.radius
    count = 3 + g._boss_index % 6
    for i in range(count):
        a = math.tau*i/count + g._world_time*(.65 if count%2 else -.65)
        px, py = x+math.cos(a)*(r+8), y+math.sin(a)*(r+8)
        c.create_polygon(px,py-8,px+6,py,px,py+8,px-6,py,fill="#ffdc88",outline="#674965")
    c.create_oval(x-46,y-24,x+46,y+18,fill="#242947",outline="#ffdd93",width=3)
    for sign in (-1,1):
        px = x+sign*21
        c.create_line(px-sign*9,y+2,px+sign*9,y-7,width=6,fill="#a4faff" if b.attack_in>.45 else "#ff775e")
    if b.attack_in < .45 and not b.entering:
        c.create_arc(x-r-8,y-r-8,x+r+8,y+r+8,start=90,extent=359*(1-b.attack_in/.45),
                     width=4,style="arc",outline="#fff197")


def engine(g):
    c, x, y = g.canvas, g.plane_x, g.plane_y
    length = 49 + math.sin(g._world_time*38)*6
    for offset, color in ((-6,"#55e5ff"),(6,"#55e5ff"),(0,"#fff4a4")):
        c.create_polygon(x-14,y+offset-4,x-length,y+offset,x-14,y+offset+4,fill=color)
    if g.power_ups.is_active("barrier") or g._player_hit_cooldown > 0 or g.chill > 0:
        c.create_oval(x-34,y-34,x+34,y+34,outline="#c2faff" if g.chill else "#fff3a2",width=3)
