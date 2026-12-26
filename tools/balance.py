"""Compare a vertical tracking pilot against bosses and 17-second waves.
Use an enlarged HP pool to measure damage without stopping on game over.
The pilot reacts every four frames, ignores hearts, and uses charged specials.
"""
import random, statistics, sys
sys.path.insert(0,"app")
from game.plane_game import PlaneGame, BOSS_TYPES
from game.hangar import PARTS
class Canvas:
    def winfo_width(self): return 900
    def winfo_height(self): return 600
    def focus_set(self): pass

def simulate(seed,index,parts):
    random.seed(seed)
    g=PlaneGame(None,Canvas(),None)
    g.draw=g._schedule_frame=lambda: None
    g.parts=set(parts)
    g.start()
    g._step(10)
    g._width,g._height=900,600
    g._boss_index=index
    g._boss_campaign_started=True
    g.state='playing'
    g.health=g.max_health=100
    hits=0
    damage=g._lose_life
    def count_hit():
        nonlocal hits
        before=g.health
        damage()
        hits+=before-g.health
    g._lose_life=count_hit
    original=g.collect_power_up
    g.collect_power_up=lambda key: original(key) if key!='extra_heart' else None
    if index>=0:
        g._spawn_boss()
        g._step(10)
    else:
        g._boss_index=-index-1
        g._elapsed=17*g._boss_index
    for frame in range(60*30 if index>=0 else 30*17):
        if frame%4==0:
            target = g._boss or min((b for b in g.balloons if b.x>g.plane_x and not b.hostile),key=lambda b:b.x,default=None)
            y=target.y if target else 300
            if g._boss:
                y+=max(-100,min(100,(target.target_y-y)*.7)) if target.kind in ('fast','battle') else 0
            if g.special_charge>=100 and len(g.balloons)>=3:
                g._activate_special()
            g._held_keys=set() if abs(y-g.plane_y)<18 else {'w' if y<g.plane_y else 's'}
        g._step(1/30)
        if index>=0 and not g._boss:break
    return round(frame/30,1),hits

print("Mean seconds and hits taken for starter and full builds (12 seeds, 60 s boss limit)")
for i in [0,1,2,3,4,5,6,7,8,9,10,11,12,-1,-4,-7,-10,-13]:
    print(BOSS_TYPES[i] if i>=0 else "wave"+str(i),end=" ")
    for build in ((),PARTS):
        runs=[simulate(n,i,build) for n in range(12)]
        print([round(statistics.mean(s),2) for s in zip(*runs)],end=" ")
    print()
