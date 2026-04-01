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
from Spells import MarkOfDeathSpell
from spells.MarkOfDeathBuff import MarkOfDeathBuff

class TestMarkOfDeath(unittest.TestCase):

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
        
        self.spell = MarkOfDeathSpell()
        self.spell.caster = self.player
        self.spell.owner = self.player
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 1

    def test_given_enemy_when_cast_mark_of_death_then_applies_buff(self):
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        self.assertTrue(self.enemy.get_buff(MarkOfDeathBuff))

    def test_given_mark_active_when_takes_damage_then_stores_damage(self):
        # Given
        list(self.spell.cast(1, 2))
        buff = self.enemy.get_buff(MarkOfDeathBuff)
        
        # When
        self.level.deal_damage(1, 2, 10, Tags.Physical, self.spell)
        self.level.deal_damage(1, 2, 20, Tags.Fire, self.spell)
        
        # Then
        self.assertEqual(buff.stored_damage, 30)

    def test_given_mark_expires_when_damage_stored_then_deals_forty_percent_damage(self):
        # Given
        list(self.spell.cast(1, 2))
        buff = self.enemy.get_buff(MarkOfDeathBuff)
        
        # Stored 50 damage. Enemy has 100 HP.
        self.level.deal_damage(1, 2, 50, Tags.Physical, self.spell)
        # Reset HP to 100 so the trigger damage is clear. 
        # Since it only took 50 damage, it's still alive.
        self.enemy.cur_hp = 100 
        
        # When - Advance 5 turns to expire mark
        for i in range(5):
            buff.advance()
            
        # Then
        # Stored 50 damage. Trigger deals 50 * 0.4 = 20 damage.
        self.assertEqual(self.enemy.cur_hp, 80)
        self.assertFalse(self.enemy.get_buff(MarkOfDeathBuff))

if __name__ == "__main__":
    unittest.main()
