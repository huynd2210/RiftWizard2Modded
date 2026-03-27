import sys
import os
import unittest
import dill as pickle

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import Game, continue_game
from Level import Level, Point, Tags
from Buff import Buff, STACK_DURATION
from Event import EventOnDeath

class PersistenceBuff(Buff):
    def on_init(self):
        self.name = "PersistenceBuff"
        self.resists[Tags.Fire] = 50
        self.stack_type = STACK_DURATION
        self.counter = 0

    def on_applied(self, owner):
        self.owner_triggers[EventOnDeath] = self.on_death

    def on_death(self, evt):
        self.counter += 1

class TestBuffPersistence(unittest.TestCase):

    def setUp(self):
        self.test_save_dir = os.path.join(_src_dir, "..", "test_saves")
        if not os.path.exists(self.test_save_dir):
            os.makedirs(self.test_save_dir)
        self.save_file = os.path.join(self.test_save_dir, "test_buff_game.dat")

    def cleanup_logging(self):
        import logging
        for name in ["damage", "Level"]:
            logger = logging.getLogger(name)
            for handler in list(logger.handlers):
                handler.close()
                logger.removeHandler(handler)

    def tearDown(self):
        self.cleanup_logging()
        if os.path.exists(self.test_save_dir):
            import shutil
            import time
            # Retry rmtree a few times for Windows
            for i in range(5):
                try:
                    shutil.rmtree(self.test_save_dir)
                    break
                except PermissionError:
                    time.sleep(0.1)

    def test_given_unit_with_buff_when_saved_and_loaded_then_buff_persists(self):
        # Given: A game with a unit that has a custom buff applied
        game = Game(generate_level=False)
        if not game.cur_level:
            game.cur_level = Level(10, 10)
        
        level = game.cur_level
        unit = game.p1
        
        if not unit.level:
            level.add_obj(unit, 5, 5)
        
        buff = PersistenceBuff()
        unit.apply_buff(buff)
        buff.turns_left = 7
        
        # When: The game is saved and then loaded
        game.save_game(self.save_file)
        loaded_game = continue_game(self.save_file)
        loaded_unit = loaded_game.p1
        loaded_buff = loaded_unit.buffs[0]
        
        # Then: The buff's properties and triggers are correctly persisted
        self.assertEqual(len(loaded_unit.buffs), 1)
        self.assertEqual(loaded_buff.name, "PersistenceBuff")
        self.assertEqual(loaded_buff.turns_left, 7)
        self.assertEqual(loaded_unit.resists[Tags.Fire], 50)
        
        # And: The persistent trigger still functions correctly
        evt = EventOnDeath(loaded_unit, None)
        loaded_game.cur_level.event_manager.raise_event(evt, loaded_unit)
        self.assertEqual(loaded_buff.counter, 1)

if __name__ == "__main__":
    unittest.main()
