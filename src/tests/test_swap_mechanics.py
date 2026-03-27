import sys
import os
import unittest

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Level import Level, Point, TEAM_PLAYER, TEAM_ENEMY
from Unit import Unit

class TestSwapMechanics(unittest.TestCase):

    def setUp(self):
        self.level = Level(10, 10)
        
        self.player = Unit()
        self.player.name = "Player"
        self.player.is_player_controlled = True
        self.player.team = TEAM_PLAYER
        self.level.add_obj(self.player, 5, 5)
        self.level.player_unit = self.player

    def test_given_player_and_ally_when_player_moves_to_ally_then_units_swap(self):
        # Given: A player at (5, 5) and an ally at (5, 6)
        ally = Unit()
        ally.name = "Ally"
        ally.team = TEAM_PLAYER
        self.level.add_obj(ally, 5, 6)
        
        # When: The player moves to (5, 6)
        is_move_allowed = self.level.can_move(self.player, 5, 6)
        self.level.act_move(self.player, 5, 6)
        
        # Then: The move is allowed, and the player and ally swap positions
        self.assertTrue(is_move_allowed)
        self.assertEqual(self.player.x, 5)
        self.assertEqual(self.player.y, 6)
        self.assertEqual(ally.x, 5)
        self.assertEqual(ally.y, 5)

    def test_given_player_and_enemy_when_player_moves_to_enemy_then_move_disallowed(self):
        # Given: A player at (5, 5) and an enemy at (5, 6)
        enemy = Unit()
        enemy.name = "Enemy"
        enemy.team = TEAM_ENEMY
        self.level.add_obj(enemy, 5, 6)
        
        # When: The player attempts to move to (5, 6)
        is_move_allowed = self.level.can_move(self.player, 5, 6)
        
        # Then: The move is disallowed
        self.assertFalse(is_move_allowed)

    def test_given_player_and_stationary_ally_when_player_moves_to_ally_then_move_disallowed(self):
        # Given: A player at (5, 5) and a stationary ally at (5, 6)
        ally = Unit()
        ally.name = "StationaryAlly"
        ally.team = TEAM_PLAYER
        ally.stationary = True
        self.level.add_obj(ally, 5, 6)
        
        # When: The player attempts to move to (5, 6)
        is_move_allowed = self.level.can_move(self.player, 5, 6)
        
        # Then: The move is disallowed
        self.assertFalse(is_move_allowed)

if __name__ == "__main__":
    unittest.main()
