"""Hangar upgrades. Each installed part contributes to the visible airframe."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    name: str
    effect: str
    cost: int
    needs: tuple[str, ...]


BRANCHES = ("GUNS", "HULL", "ENGINE", "ENERGY", "SUPPORT")
COLORS = ("#ffac72", "#8de0c6", "#89c9ff", "#ceaff5", "#ffda75")
PARTS = {}
for row, branch in enumerate((
    (("Bore", "Shots travel 12% faster"), ("Loader", "Fire interval reduced by 6%"),
     ("Scope", "Shots gain 2 px hit radius"), ("Rifling", "Shots travel another 12% faster"),
     ("Cycler", "Fire interval reduced by another 6%"), ("Railgun", "Every sixth volley deals double damage")),
    (("Plating", "Start with one extra heart"), ("Lining", "Gain 0.2 s more recovery after a hit"),
     ("Alloy", "Carry one extra overheal heart"), ("Bulwark", "Start with another extra heart"),
     ("Nanoskin", "Gain another 0.2 s of recovery"), ("Phoenix", "Survive one lethal hit per flight")),
    (("Fins", "Fly 6% faster"), ("Intake", "Halve frost duration"),
     ("Turbine", "Fly another 6% faster"), ("Vector", "Boost pickups last 4 s longer"),
     ("Jet", "Fly another 6% faster"), ("Afterburn", "Start each flight with a speed boost")),
    (("Cell", "Begin with 20% special charge"), ("Coil", "Gain one more charge per pop"),
     ("Flux", "Gain 15% charge after each boss"), ("Arc", "Begin with another 20% charge"),
     ("Dynamo", "Gain another charge per pop"), ("Nova", "Special also deals 3 boss damage")),
    (("Beacon", "Pickup range grows by 12 px"), ("Cargo", "Drop chance increases by 2 points"),
     ("Relay", "Timed pickups last 1 s longer"), ("Tractor", "Pickup range grows another 12 px"),
     ("Supply", "Drop chance increases another 2 points"), ("Hangar", "Repair one more heart after each boss")),
)):
    for col, (name, effect) in enumerate(branch):
        needs = () if not col else (branch[col-1][0],)
        if col == 5:
            needs += ("Coil", "Beacon", "Lining", "Scope", "Intake")[row],
        PARTS[name] = Part(name, effect, (20, 40, 65, 95, 135, 180)[col], needs)


def credits(stats):
    return 20 + stats["balloons_popped"] + 18 * stats["bosses_defeated"]


def aircraft(c, x, y, owned, scale=1):
    def poly(color, *points):
        coords = [(x if i%2 == 0 else y) + value*scale for i, value in enumerate(points)]
        c.create_polygon(*coords, fill=color, outline="#213455", width=max(1, scale*.45))

    guns, hull, motor, energy, support = [
        sum(name in owned for name in list(PARTS)[i:i+6]) for i in range(0,30,6)
    ]
    for side in (-1, 1):
        tip = side*(14 + motor*1.55)
        poly("#437fbd", -12,0, -10,tip, -5,tip, 9,0)
        poly("#dcefff", -10,tip, -5,tip, -3,tip*.76, -10,tip*.76)
        if motor:
            poly(COLORS[2],-17,side*6,-19-motor,side*12,-11,side*10,-6,side*5)
        if guns:
            poly(COLORS[0], -4,side*7, 8+guns*2,side*7, 8+guns*2,side*10, -4,side*10)
        if support:
            a = 2+support
            poly(COLORS[4], -7-a,tip,-7,tip-3,-7+a,tip,-7,tip+3)
    thickness = 5 + hull*.55
    poly("#dbf4ff" if not hull else "#85e2cc",-20,-4,-5,-thickness,12,-5,23,0,12,5,-5,thickness,-20,4)
    poly("#4387ad",-17,1,18,1,9,5,-14,4)
    poly("#20395e",0,-3,5,-7,11,-6,15,-2,10,0,2,0)
    poly("#96edff",4,-4,7,-6,11,-4,9,-2)
    for i in range(hull):
        a = -15+i*3
        c.create_line(x+a*scale,y+2*scale,x+(a+1)*scale,y+5*scale,fill="#faffea",width=scale)
    if energy:
        poly("#724ba1",-21,-5,-15,-5,-15,5,-21,5)
        poly("#efbfff",-21,-4,-21-energy*2,0,-21,4)
    if len(owned)==30:
        poly("#ffd65f",12,-5,25,0,12,5,17,0)
