from unittest import TestCase
from unittest.mock import Mock
from app.game.plane_game import PlaneGame, POWER_UP_CATALOG, BOSS_TYPES
from app.game.hangar import PARTS
from app.game.skybound import ENEMIES
import random


class Campaign(TestCase):
    def setUp(self):
        random.seed(42)
        c = Mock()
        c.winfo_width.return_value = 900
        c.winfo_height.return_value = 600
        self.g = PlaneGame(Mock(), c, Mock())
        self.g.start()
        self.g.state = "playing"

    def test_all_encounters(self):
        g = self.g
        self.assertEqual(len(BOSS_TYPES),13)
        for i,kind in enumerate(BOSS_TYPES):
            self.assertEqual(g._boss_index,i)
            g._spawn_boss()
            g._step(20)
            self.assertEqual(g.state,"playing")
            g._update_boss(1.3)
            self.assertTrue(g.balloons, kind)
            g.draw()
            g.canvas.reset_mock()
            g._defeat_boss()
        self.assertEqual(g.state,"boss_victory")

    def test_enemies(self):
        g = self.g
        g._boss_index = 12
        seen = set()
        for _ in range(400):
            g._spawn_balloon()
            b = g.balloons.pop()
            if b.kind not in ENEMIES or b.kind in seen:
                continue
            seen.add(b.kind)
            g.balloons = [b]
            g.projectiles.clear()
            g._spawn_in = 20
            for _ in range(80):
                g._step(.03)
            g.draw()
            g.canvas.reset_mock()
            g.balloons.clear()
        self.assertEqual(seen,set(ENEMIES))

    def test_full_build(self):
        g = self.g
        g.parts = set(PARTS)
        g.start()
        self.assertEqual(g.health,5)
        for u in POWER_UP_CATALOG:
            g.collect_power_up(u.key)
        g.draw()
        g._lose_life()
        self.assertEqual(g.health,6)
        g.power_ups.update(30)
        g.health = 1
        g._lose_life()
        self.assertFalse(g.revive)
        self.assertEqual(g.health,1)
