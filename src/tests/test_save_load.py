import sys
import os
import unittest
import shutil

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import Game, continue_game
from Level import Point
from Spells import FireballSpell

class TestSaveLoad(unittest.TestCase):

    def setUp(self):
        # Create a clean project root for saves during testing if needed
        # But we'll just use a specific filename to avoid messing with 'saves' folder
        self.test_save_dir = os.path.join(_src_dir, "..", "test_saves")
        if not os.path.exists(self.test_save_dir):
            os.makedirs(self.test_save_dir)
        self.save_file = os.path.join(self.test_save_dir, "test_game.dat")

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
            import time
            # Retry rmtree a few times for Windows
            for i in range(5):
                try:
                    shutil.rmtree(self.test_save_dir)
                    break
                except PermissionError:
                    time.sleep(0.1)

    def test_given_game_state_when_game_saved_and_loaded_then_state_is_preserved(self):
        # Given
        # Create a game state
        game = Game(generate_level=False)
        game.p1.max_hp = 123
        game.p1.cur_hp = 123
        game.p1.mana = 456
        game.level_num = 5
        
        # Add a spell
        spell = FireballSpell()
        game.p1.add_spell(spell)
        spell.cur_charges = 7
        
        # When
        # Save game
        game.save_game(self.save_file)
        
        # Load game
        loaded_game = continue_game(self.save_file)
        
        # Then
        # Verify attributes
        self.assertEqual(loaded_game.p1.max_hp, 123)
        self.assertEqual(loaded_game.p1.mana, 456)
        self.assertEqual(loaded_game.level_num, 5)
        self.assertEqual(len(loaded_game.p1.spells), 1)
        self.assertEqual(loaded_game.p1.spells[0].name, "Fireball")
        self.assertEqual(loaded_game.p1.spells[0].cur_charges, 7)

    def test_given_complex_game_state_when_game_saved_and_loaded_then_all_attributes_are_preserved(self):
        # Given
        game = Game(generate_level=True, seed=0.12345)
        original_hp = game.p1.cur_hp
        original_pos = (game.p1.x, game.p1.y)
        original_level_id = game.cur_level.gen_params.level_id if game.cur_level.gen_params else None
        
        # When
        game.save_game(self.save_file)
        loaded_game = continue_game(self.save_file)
        
        # Then
        self.assertEqual(loaded_game.p1.cur_hp, original_hp)
        self.assertEqual((loaded_game.p1.x, loaded_game.p1.y), original_pos)
        if original_level_id:
            self.assertEqual(loaded_game.cur_level.gen_params.level_id, original_level_id)

if __name__ == "__main__":
    unittest.main()
