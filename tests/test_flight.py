import unittest
from unittest.mock import Mock

from app.game.plane_game import PlaneGame, SPECIAL_CHARGE_MAX, STARTING_HEALTH


class FlightTests(unittest.TestCase):
    def setUp(self):
        canvas = Mock()
        canvas.winfo_width.return_value = 960
        canvas.winfo_height.return_value = 540
        self.game = PlaneGame(Mock(), canvas, Mock())
        self.game.draw = Mock()
        self.game.start()
        self.game.state = "playing"

    def test_special_clears_balloons_and_spares_boss(self):
        game = self.game
        game.balloons.extend([object(), object()])
        boss = game._boss = Mock(health=12)
        game.special_charge = SPECIAL_CHARGE_MAX
        game.handle_keypress("space")
        self.assertEqual(game.balloons, [])
        self.assertIs(game._boss, boss)
        self.assertEqual(boss.health, 12)
        self.assertEqual(game.special_charge, 0)

    def test_partial_charge_and_pause_block_special(self):
        game = self.game
        balloon = object()
        game.balloons.append(balloon)
        for state, charge in [("playing", SPECIAL_CHARGE_MAX - 1),
                              ("paused", SPECIAL_CHARGE_MAX)]:
            with self.subTest(state=state):
                game.state = state
                game.special_charge = charge
                game.handle_keypress("space")
                self.assertEqual(game.balloons, [balloon])
                self.assertEqual(game.special_charge, charge)

    def test_new_flight_resets_overheal_and_charge(self):
        game = self.game
        game.collect_power_up("extra_heart")
        self.assertEqual(game.health, STARTING_HEALTH + 1)
        game.special_charge = SPECIAL_CHARGE_MAX
        game.start()
        self.assertEqual(game.health, STARTING_HEALTH)
        self.assertEqual(game.max_health, STARTING_HEALTH)
        self.assertEqual(game.special_charge, 0)
