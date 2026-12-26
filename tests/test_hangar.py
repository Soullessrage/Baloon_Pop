import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
from ui.main_window import StatsStore
from game.hangar import PARTS


class HangarTests(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/"record.json"
        self.store = StatsStore(self.path)

    def test_purchase_and_reload(self):
        self.assertFalse(self.store.install("Railgun"))
        self.assertTrue(self.store.install("Bore"))
        self.assertFalse(self.store.install("Bore"))
        self.assertFalse(self.store.install("Fins"))
        self.store.record_balloon_popped()
        self.store.record_boss_defeated()
        saved = StatsStore(self.path)
        self.assertEqual(saved.parts, {"Bore"})
        self.assertEqual(saved.balance(), 19)

    def test_old_save_and_dependencies(self):
        self.path.write_text('{"balloons_popped": 3000}')
        store = StatsStore(self.path)
        for key in list(PARTS)[:5]:
            self.assertTrue(store.install(key))
        self.assertFalse(store.install("Railgun"))
        for key in PARTS:
            if key not in store.parts and len(PARTS[key].needs) < 2:
                self.assertTrue(store.install(key))
        for key in PARTS:
            if key not in store.parts:
                self.assertTrue(store.install(key))
        self.assertEqual(len(StatsStore(self.path).parts), 30)

    def test_save_failure_refunds_purchase(self):
        with patch.object(self.store, "_save", return_value=False):
            with self.assertRaises(OSError):
                self.store.install("Bore")
        self.assertFalse(self.store.parts)
        self.assertEqual(self.store.balance(), 20)
