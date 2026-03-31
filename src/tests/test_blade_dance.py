import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui', 'content/spells']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import *
from Level import *
from Unit import *
from Spells import BladeDanceSpell
from spells.BladeDanceBuff import BladeDanceBuff
from Buff import Stun

class TestBladeDance(unittest.TestCase):

    def setUp(self):
        self.level = Level(10, 10)
        self.player = Unit()
        self.player.name = "Player"
        self.player.team = TEAM_PLAYER
        self.player.is_player_controlled = True
        self.level.add_obj(self.player, 1, 1)

        self.enemy = Unit()
        self.enemy.name = "Enemy"
        self.enemy.team = TEAM_ENEMY
        self.enemy.max_hp = 100
        self.enemy.cur_hp = 100
        self.level.add_obj(self.enemy, 3, 3) # Dist (3-1) + (3-1) = 4
        
        self.spell = BladeDanceSpell()
        self.spell.caster = self.player
        self.spell.owner = self.player
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 10

    def test_given_enemy_in_range_when_checking_can_cast_then_true(self):
        # Enemy is at (3, 3), player at (1, 1). Manhattan distance is 4. Range is 5.
        self.assertTrue(self.spell.can_cast(3, 3))

    def test_given_enemy_out_of_manhattan_range_when_checking_can_cast_then_false(self):
        # Move enemy to (4, 4). Dist (4-1) + (4-1) = 6.
        self.level.act_move(self.enemy, 4, 4, teleport=True)
        self.assertFalse(self.spell.can_cast(4, 4))

    def test_given_enemy_when_cast_blade_dance_then_dashes_behind_and_deals_damage(self):
        # Given
        # Enemy at (3, 3), Player at (1, 1). 
        # bx = 3 + sign(3-1) = 4, by = 3 + sign(3-1) = 4.
        
        # When
        list(self.spell.cast(3, 3))
        
        # Then
        self.assertEqual(self.player.x, 4)
        self.assertEqual(self.player.y, 4)
        self.assertEqual(self.enemy.cur_hp, 90) # 100 - 10 (0 stacks)
        
        # Check stacks
        buff = self.player.get_buff(BladeDanceBuff)
        self.assertEqual(buff.stacks, 1)
        self.assertEqual(buff.buff_type, BUFF_TYPE_BLESS) # Should be BLESS to reset on level end

    def test_given_stacks_when_cast_then_deals_increased_damage_and_updates_tooltip(self):
        # Given
        buff = BladeDanceBuff()
        buff.stacks = 2
        self.player.apply_buff(buff, 1000)
        
        # When
        list(self.spell.cast(3, 3))
        
        # Then
        # 10 + 5 * 2 = 20 damage
        self.assertEqual(self.enemy.cur_hp, 80)
        
        # Tooltip should reflect new stats (3 stacks total now)
        desc = self.spell.get_description()
        self.assertIn("Current Stacks: [ 3", desc)
        self.assertIn("Current Damage: [ 25", desc) # 10 + 5*3 = 25

    def test_given_stunned_enemy_when_cast_then_deals_multiplied_damage_and_continues_turn(self):
        # Given
        stun = Stun()
        self.enemy.apply_buff(stun, 3)
        
        # When
        list(self.spell.cast(3, 3))
        
        # Then
        # damage = (10 + 5*0) * 3 = 30
        self.assertEqual(self.enemy.cur_hp, 70)
        self.assertFalse(self.enemy.get_buff(Stun))
        self.assertTrue(self.spell.get_stat('quick_cast'))

    def test_given_lethal_damage_when_cast_then_continues_turn(self):
        # Given
        self.enemy.cur_hp = 5
        
        # When
        list(self.spell.cast(3, 3))
        
        # Then
        self.assertFalse(self.enemy.is_alive())
        self.assertTrue(self.spell.get_stat('quick_cast'))

    def test_given_non_lethal_non_stun_when_cast_then_puts_on_cooldown(self):
        # When
        list(self.spell.cast(3, 3))
        
        # Then
        self.assertEqual(self.player.cool_downs.get(self.spell, 0), 3)
        self.assertFalse(self.spell.get_stat('quick_cast'))

    def test_given_enemy_over_chasm_when_checking_can_cast_then_false(self):
        # Given
        self.level.make_chasm(3, 3)
        
        # Then
        self.assertFalse(self.spell.can_cast(3, 3))

if __name__ == "__main__":
    unittest.main()
