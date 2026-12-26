"""Skybound campaign rules and attack patterns."""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Enemy:
    tier: int
    hp: int
    speed: int
    color: str
    mark: str
    ability: str


ENEMIES = {
    "skipper": Enemy(1, 1, 119, "#ef8271", "^", "Hops over the firing line"),
    "leaf": Enemy(1, 1, 104, "#36b995", "L", "Glides down in wide arcs"),
    "bubble": Enemy(1, 1, 110, "#50bfe0", "O", "Inflates and contracts"),
    "brake": Enemy(1, 1, 145, "#df80c4", "II", "Stops briefly mid-flight"),
    "dart": Enemy(2, 1, 133, "#eb6346", ">", "Sprints on its final approach"),
    "kite": Enemy(2, 1, 113, "#697ce6", "K", "Climbs then dives"),
    "echo": Enemy(2, 1, 114, "#ac69db", "E", "Reverses once to dodge"),
    "magnet": Enemy(2, 1, 108, "#3578af", "M", "Pulls toward your altitude"),
    "pearl": Enemy(2, 2, 95, "#549ea9", "P", "Accelerates when cracked"),
    "vault": Enemy(3, 1, 123, "#9f63b4", "V", "Jumps a lane halfway across"),
    "pin": Enemy(3, 1, 119, "#bb416c", "!", "Shoots one aimed thorn"),
    "shell": Enemy(3, 2, 101, "#596f94", "S", "Blocks shots in short pulses"),
    "rocket": Enemy(3, 1, 110, "#ee883c", "R", "Locks on then charges"),
    "spinner": Enemy(3, 1, 115, "#4485ca", "@", "Loops around its flight path"),
    "frost": Enemy(4, 2, 101, "#259dbd", "F", "Chills your engine on contact"),
    "medic": Enemy(4, 2, 94, "#d84d75", "+", "Repairs nearby allies once"),
    "twin": Enemy(4, 1, 114, "#8059cc", "T", "Splits into two shards on pop"),
    "phantom": Enemy(4, 1, 118, "#756baf", "?", "Phases through shots briefly"),
    "storm": Enemy(5, 2, 105, "#5751a3", "Z", "Fires a three-way volley"),
    "warden": Enemy(5, 3, 88, "#447895", "W", "Shields nearby allies once"),
    "comet": Enemy(5, 1, 139, "#dc4942", "*", "Dashes and sheds a mine"),
}


@dataclass(frozen=True)
class Boss:
    hp: int
    color: str
    ability: str
    interval: float = 2.0


BOSSES = {
    "heavy": Boss(12, "#e66b91", "Break the armored pairs with two hits."),
    "breeze": Boss(15, "#249eae", "Slip between the three fan shots.", 2.3),
    "fast": Boss(14, "#529ee5", "Keep moving to escape the seekers."),
    "orbit": Boss(18, "#8962bc", "A spinning ring leaves moving gaps.", 2.2),
    "bishop": Boss(20, "#bd5684", "Move out of the crossing diagonals.", 2.1),
    "tide": Boss(22, "#187ba4", "Weave through the rolling wave.", 2.0),
    "forge": Boss(24, "#de7346", "Break the slow armored cannonball.", 2.2),
    "loom": Boss(25, "#ba629a", "Find the open lane in the curtain.", 2.7),
    "viper": Boss(26, "#289873", "Sidestep the accelerating shot train.", 2.35),
    "eclipse": Boss(28, "#605aa0", "Dodge the central shot and its two seekers.", 2.95),
    "prism": Boss(30, "#517bd2", "Watch the alternating wide and narrow fans.", 2.45),
    "tempest": Boss(32, "#8054ac", "Move between the falling rain and aimed shots.", 2.85),
    "battle": Boss(45, "#9258b9", "The final ace mixes armor and seekers."),
}


def move(game, b, dt):
    """Advance one enemy. Use elapsed seconds so patterns survive frame drops."""
    b.age += dt
    t = b.age
    k = b.kind
    dx = b.speed
    dy = 0
    aim = game.plane_y - b.y
    b.indestructible = b.guard > 0
    b.guard = max(0, b.guard - dt)
    if k == "skipper":
        b.y = b.origin - 44 * abs(math.sin(2.6*t))
    elif k == "leaf":
        dy = 25 + 60 * math.sin(t*2)
        dx += 29 * math.cos(t*2)
    elif k == "bubble":
        b.radius = 19 + 6 * math.sin(t*4)
    elif k == "brake" and 1.5 <= t < 2.2:
        dx = 0
    elif k == "dart" and b.x < game._width * .43:
        dx *= 1.65
    elif k == "kite":
        dy = -76 if t < 1.8 else 66
    elif k == "echo" and 1.65 <= t < 2.25:
        dx = -90
    elif k == "magnet":
        dy = max(-64, min(64, aim))
    elif k == "pearl" and b.health == 1:
        dx *= 1.8
    elif k == "vault" and not b.used and b.x < game._width * .57:
        b.y += 95 if b.y < game._height/2 else -95
        b.used = True
    elif k == "shell" and t % 2 < .55:
        b.indestructible = True
    elif k == "phantom" and 1.7 < t < 2.65:
        b.indestructible = True
        dy = -60
    elif k == "spinner":
        dx += 155 * math.cos(t*4)
        dy = 155 * math.sin(t*4)
    elif k == "rocket":
        if t < 1.8:
            dy = max(-94, min(94, aim))
        else:
            dx = 208
    elif k in ("pin", "storm", "medic", "warden", "comet") and t >= 1.65:
        if k == "comet":
            dx = 209
        if not b.used:
            b.used = True
            if k in ("pin", "storm"):
                angle = math.atan2(aim, game.plane_x - b.x)
                for offset in ((0,) if k == "pin" else (-.28, 0, .28)):
                    game._orb(b.x, b.y, angle + offset, 190, b.color)
            elif k == "comet":
                game._orb(b.x, b.y, math.pi, 16, b.color, radius=15)
            else:
                for ally in game.balloons:
                    if ally is b or ally.hostile or math.hypot(ally.x-b.x, ally.y-b.y) > 245:
                        continue
                    if k == "medic":
                        ally.health = min(3, ally.health + 1)
                    else:
                        ally.guard = 1.1
    b.x -= dx * dt
    b.y = max(60, min(game._height-45, b.y + dy*dt))


def attack(game, boss):
    spec = BOSSES[boss.kind]
    n = boss.volley
    boss.volley += 1
    x, y = boss.x, boss.y
    aim = math.atan2(game.plane_y-y, game.plane_x-x)

    def shoot(angle, speed=185, **kwargs):
        game._orb(x, y, angle, speed, spec.color, **kwargs)

    match boss.kind:
        case "breeze":
            for a in (-.38, 0, .38):
                shoot(aim+a, 155)
        case "orbit":
            for i in range(12):
                shoot(i*math.tau/12 + n*.22, 150)
        case "bishop":
            for sign in (-1, 1):
                game._orb(x, y+sign*70, math.pi+sign*.22, 190, spec.color, radius=16)
        case "tide":
            for i in range(6):
                game._orb(x+i*20, y+48*math.sin(i*1.2+n), math.pi, 174, spec.color)
        case "forge":
            shoot(aim, 132, hp=2, radius=26)
            for a in (-.48, .48):
                shoot(aim+a, 210)
        case "loom":
            for i in range(7):
                if i != (n*3+2) % 7:
                    game._orb(game._width-20, (i+.5)*game._height/7, math.pi, 150, spec.color, radius=19)
        case "viper":
            for speed in (245, 188, 135):
                shoot(aim, speed)
        case "eclipse":
            shoot(aim, 225)
            for sign in (-1, 1):
                game._orb(x, y+sign*68, aim, 88, spec.color, seeking=True)
        case "prism":
            for i in range(-2, 3):
                shoot(aim+i*(.19 if n%2 else .38), 202)
        case "tempest":
            for i in range(4):
                game._orb((i+.25+.5*(n%2))*game._width/4, 8, math.pi/2, 158, spec.color)
            shoot(aim, 220)
    boss.attack_in = spec.interval * (.86 if boss.health <= spec.hp/2 else 1)
