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
from Spells import RadiantVolleySpell
from spells.RadianceBuff import RadianceBuff

class TestRadiantVolley(unittest.TestCase):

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
        self.level.add_obj(self.enemy, 1, 2)
        
        self.spell = RadiantVolleySpell()
        self.spell.caster = self.player
        self.spell.owner = self.player
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 25

    def test_given_high_hp_enemy_when_cast_then_deals_damage_and_adds_stacks(self):
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        # 9 bolts * 1 damage = 9 damage. 100 - 9 = 91.
        self.assertEqual(self.enemy.cur_hp, 91)
        buff = self.enemy.get_buff(RadianceBuff)
        self.assertEqual(buff.stacks, 9)

    def test_given_low_hp_enemy_when_cast_then_executes_mid_volley(self):
        # Given
        # Enemy has 5 HP. 
        # Bolt 1: 4 HP, 1 stack. 4 > 1.
        # Bolt 2: 3 HP, 2 stacks. 3 > 2.
        # Bolt 3: 2 HP, 3 stacks. 2 <= 3. DIE.
        self.enemy.cur_hp = 5
        
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        self.assertFalse(self.enemy.is_alive())
        # Should have stopped after bolt 3 (or bolt 3 killed it)
        # Check stacks if it survived, but it shouldn't.
        # If it died mid volley, the loop breaks.

    def test_given_existing_stacks_when_cast_then_executes_faster(self):
        # Given
        # Enemy has 10 HP.
        # Already has 5 stacks.
        self.enemy.cur_hp = 10
        buff = RadianceBuff()
        buff.stacks = 5
        self.enemy.apply_buff(buff)
        
        # Bolt 1: 9 HP, 6 stacks. 9 > 6.
        # Bolt 2: 8 HP, 7 stacks. 8 > 7.
        # Bolt 3: 7 HP, 8 stacks. 7 <= 8. DIE.
        
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        self.assertFalse(self.enemy.is_alive())

if __name__ == "__main__":
    unittest.main()
