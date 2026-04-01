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
from Spells import EtherealChainsSpell
from spells.EtherealChainsBuff import EtherealChainsBuff
from Buff import Stun

class TestEtherealChains(unittest.TestCase):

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
        self.level.add_obj(self.enemy, 1, 3) # Dist 2
        
        self.spell = EtherealChainsSpell()
        self.spell.caster = self.player
        self.spell.owner = self.player
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 10

    def test_given_enemy_when_cast_ethereal_chains_then_deals_damage_and_applies_buff(self):
        # When
        list(self.spell.cast(1, 3))
        
        # Then
        self.assertEqual(self.enemy.cur_hp, 90) # 100 - 10
        self.assertTrue(self.enemy.get_buff(EtherealChainsBuff))

    def test_given_buff_active_when_stays_in_los_for_two_turns_then_deals_big_damage_and_stuns(self):
        # Given
        list(self.spell.cast(1, 3))
        buff = self.enemy.get_buff(EtherealChainsBuff)
        
        # When - Turn 1
        buff.advance()
        self.assertEqual(buff.turns_left, 1)
        self.assertEqual(self.enemy.cur_hp, 90)
        self.assertFalse(self.enemy.get_buff(Stun))
        
        # When - Turn 2
        buff.advance()
        
        # Then
        # turns_left should be 0, and effect triggered
        self.assertEqual(self.enemy.cur_hp, 70) # 90 - 20
        self.assertTrue(self.enemy.get_buff(Stun))
        self.assertFalse(self.enemy.get_buff(EtherealChainsBuff))

    def test_given_buff_active_when_los_broken_then_buff_removed(self):
        # Given
        list(self.spell.cast(1, 3))
        buff = self.enemy.get_buff(EtherealChainsBuff)
        
        # Break LOS by making a wall
        self.level.make_wall(1, 2)
        
        # When
        buff.advance()
        
        # Then
        self.assertFalse(self.enemy.get_buff(EtherealChainsBuff))
        self.assertEqual(self.enemy.cur_hp, 90) # No extra damage
        self.assertFalse(self.enemy.get_buff(Stun))

if __name__ == "__main__":
    unittest.main()
