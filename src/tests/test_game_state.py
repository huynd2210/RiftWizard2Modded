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

from Game import *
from Level import *
from Spells import *
from Monsters import *

class TestGameState(unittest.TestCase):

    def setUp(self):
        self.level = Level(10, 10)
        self.player = Unit()
        self.player.name = "Player"
        self.player.team = TEAM_PLAYER
        self.player.is_player_controlled = True
        self.player.max_hp = 100
        self.player.cur_hp = 100
        self.level.add_obj(self.player, 1, 1)
        self.level.player_unit = self.player

    def test_given_level_and_unit_when_unit_added_to_level_then_unit_is_at_correct_position(self):
        # Given
        unit = Unit()
        unit.name = "Enemy"
        unit.team = TEAM_ENEMY
        
        # When
        self.level.add_obj(unit, 2, 2)
        
        # Then
        self.assertEqual(self.level.get_unit_at(2, 2), unit)
        self.assertEqual(unit.x, 2)
        self.assertEqual(unit.y, 2)

    def test_given_player_and_enemy_when_player_attacks_enemy_then_enemy_hp_decreases(self):
        # Given
        enemy = Unit()
        enemy.max_hp = 20
        enemy.cur_hp = 20
        enemy.team = TEAM_ENEMY
        self.level.add_obj(enemy, 1, 2)
        
        # When
        # Manually deal damage using a spell source
        spell = SimpleMeleeAttack(damage=5)
        self.player.add_spell(spell)
        self.level.deal_damage(1, 2, 5, Tags.Physical, spell)
        
        # Then
        self.assertEqual(enemy.cur_hp, 15)

    def test_given_enemy_near_player_when_turn_advances_then_enemy_attacks_player(self):
        # Given
        enemy = Unit()
        enemy.max_hp = 10
        enemy.cur_hp = 10
        enemy.team = TEAM_ENEMY
        # Give enemy a simple melee attack
        enemy.add_spell(SimpleMeleeAttack(damage=5))
        self.level.add_obj(enemy, 1, 2)
        
        # When
        # Advancing a full turn should trigger AI
        self.level.requested_action = PassAction()
        self.level.advance(full_turn=True)
        
        # Then
        # Player is at (1,1), enemy at (1,2). Enemy should attack player.
        self.assertEqual(self.player.cur_hp, 95)

    def test_given_enemy_on_level_when_enemy_killed_then_enemy_removed_from_level(self):
        # Given
        enemy = Unit()
        enemy.max_hp = 10
        enemy.cur_hp = 10
        self.level.add_obj(enemy, 2, 2)
        
        # When
        # unit.kill() calls level.remove_obj(self)
        enemy.kill()
        
        # Then
        self.assertIsNone(self.level.get_unit_at(2, 2))
        self.assertNotIn(enemy, self.level.units)

    def test_given_enemies_in_radius_when_fireball_cast_then_all_enemies_take_damage(self):
        # Given
        enemy1 = Unit()
        enemy1.team = TEAM_ENEMY
        self.level.add_obj(enemy1, 4, 4)
        
        enemy2 = Unit()
        enemy2.team = TEAM_ENEMY
        self.level.add_obj(enemy2, 5, 5)

        spell = FireballSpell()
        self.player.add_spell(spell)
        spell.damage = 10
        spell.radius = 2
        
        # When
        # Cast at (4,4)
        self.level.requested_action = PassAction()
        self.level.act_cast(self.player, spell, 4, 4)
        self.level.advance(full_turn=True)
        
        # Then
        # Both should be hit (dist (4,4) to (5,5) is 1.41, within radius 2)
        self.assertLess(enemy1.cur_hp, enemy1.max_hp)
        self.assertLess(enemy2.cur_hp, enemy2.max_hp)

if __name__ == "__main__":
    unittest.main()
