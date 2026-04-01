import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import *
from Level import *
from Unit import *
from Arena import ArenaDummyHighHP, ArenaDummyRespawn, ArenaChest, ArenaRegenBuff

class TestArena(unittest.TestCase):

    def setUp(self):
        self.level = Level(15, 15)
        self.player = Unit()
        self.player.name = "Player"
        self.player.team = TEAM_PLAYER
        self.player.is_player_controlled = True
        self.level.add_obj(self.player, 7, 7)

    def test_given_high_hp_dummy_when_damaged_then_regens_after_10_turns(self):
        # Given
        dummy = ArenaDummyHighHP()
        self.level.add_obj(dummy, 10, 7)
        dummy.cur_hp = 5000
        
        # When
        for _ in range(9):
            dummy.advance_buffs()
        
        # Then (9 turns passed, no regen yet)
        self.assertEqual(dummy.cur_hp, 5000)
        
        # When (10th turn)
        dummy.advance_buffs()
        
        # Then
        self.assertEqual(dummy.cur_hp, 10000)

    def test_given_respawn_dummy_when_killed_then_respawns_after_one_turn(self):
        # Given
        dummy = ArenaDummyRespawn()
        self.level.add_obj(dummy, 10, 10)
        
        # When
        dummy.kill()
        
        # Check that a spawner unit exists
        spawner = next((u for u in self.level.units if u.name == "Spawner"), None)
        self.assertIsNotNone(spawner)
        
        # Advance spawner's turn (this calls on_advance of its buffs)
        spawner.advance_buffs()
        
        # Then
        # New dummy should exist at (10, 10)
        new_dummy = next((u for u in self.level.units if u.name == "Respawning Dummy"), None)
        self.assertIsNotNone(new_dummy)
        self.assertEqual(new_dummy.x, 10)
        self.assertEqual(new_dummy.y, 10)
        # Spawner should be removed
        self.assertNotIn(spawner, self.level.units)

    def test_given_arena_chest_when_entered_then_grants_items_and_stays(self):
        # Given
        chest = ArenaChest()
        self.level.add_prop(chest, 5, 7)
        
        # When
        chest.on_player_enter(self.player)
        
        # Then
        self.assertGreater(len(self.player.items), 0)
        self.assertIn(chest, self.level.props) # Should NOT be removed

if __name__ == "__main__":
    unittest.main()
