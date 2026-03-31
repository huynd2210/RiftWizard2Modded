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
from Spells import ChromaticSigilSpell
from spells.ChromaticSigilBuff import ChromaticSigilBuff

class TestChromaticSigil(unittest.TestCase):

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
        
        self.spell = ChromaticSigilSpell()
        self.spell.owner = self.player # Ensure spell has an owner for logging
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 5

    def test_given_enemy_when_cast_chromatic_sigil_then_deals_damage_and_applies_buff(self):
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        self.assertEqual(self.enemy.cur_hp, 91) # 100 - 9 damage
        self.assertTrue(any(isinstance(b, ChromaticSigilBuff) for b in self.enemy.buffs))

    def test_given_enemy_with_sigil_when_takes_same_element_damage_then_takes_extra_damage_and_buff_removed(self):
        # Given
        list(self.spell.cast(1, 2))
        buff = next(b for b in self.enemy.buffs if isinstance(b, ChromaticSigilBuff))
        sigil_element = buff.sigil_element
        
        self.enemy.cur_hp = 100 # Reset HP
        
        # When
        # Deal 10 damage of the same element
        self.level.deal_damage(1, 2, 10, sigil_element, self.spell)
        
        # Then
        # 10 initial damage + 18 trigger damage = 28
        self.assertEqual(self.enemy.cur_hp, 72)
        # Check that the buff is removed
        self.assertNotIn(buff, self.enemy.buffs)
        
    def test_given_enemy_with_sigil_when_takes_different_element_damage_then_no_extra_damage(self):
        # Given
        list(self.spell.cast(1, 2))
        buff = next(b for b in self.enemy.buffs if isinstance(b, ChromaticSigilBuff))
        
        # Pick an element different from the sigil
        elements = [Tags.Physical, Tags.Fire, Tags.Lightning, Tags.Dark, Tags.Poison, Tags.Holy, Tags.Arcane, Tags.Ice]
        other_element = next(e for e in elements if e != buff.sigil_element)
        
        self.enemy.cur_hp = 100 # Reset HP
        
        # When
        self.level.deal_damage(1, 2, 10, other_element, self.spell)
        
        # Then
        # Only the 10 initial damage
        self.assertEqual(self.enemy.cur_hp, 90)

    def test_given_low_hp_enemy_when_killed_by_chromatic_sigil_then_charge_refunded(self):
        # Given
        self.enemy.cur_hp = 5 # Low enough to die from the 9 initial damage
        initial_charges = self.spell.cur_charges
        
        # When
        list(self.spell.cast(1, 2))
        
        # Then
        self.assertFalse(self.enemy.is_alive())
        # Charges decrease by 1 when casting, then refund by 1, so it should be same as initial
        # Wait, the game loop handles cost BEFORE calling cast(). 
        # In this test we didn't call `can_cast` or `pay_cost`, we just called `cast`.
        # So we started at 5, inside cast it refunded 1. Total is 6.
        self.assertEqual(self.spell.cur_charges, initial_charges + 1)
        
    def test_given_enemy_with_sigil_when_killed_later_then_charge_refunded(self):
        # Given
        list(self.spell.cast(1, 2)) # Enemy takes 9 damage, gets sigil
        initial_charges = self.spell.cur_charges
        
        # When
        self.enemy.kill() # Trigger death
        
        # Then
        # The buff's on_death should trigger and refund 1 charge
        self.assertEqual(self.spell.cur_charges, initial_charges + 1)

    def test_given_enemy_with_sigil_when_recast_then_replaces_old_sigil(self):
        # Given
        list(self.spell.cast(1, 2)) # First sigil
        buff1 = next(b for b in self.enemy.buffs if isinstance(b, ChromaticSigilBuff))
        
        # When
        list(self.spell.cast(1, 2)) # Second sigil
        buffs = [b for b in self.enemy.buffs if isinstance(b, ChromaticSigilBuff)]
        
        # Then
        self.assertEqual(len(buffs), 1)
        self.assertNotEqual(buffs[0], buff1) # Should be a different buff instance (and possibly different element)

    def test_given_enemy_with_sigil_when_killed_by_recast_then_only_refunds_one_charge(self):
        # Given
        list(self.spell.cast(1, 2)) # First sigil
        self.enemy.cur_hp = 5 # Low enough to die from next cast
        initial_charges = self.spell.cur_charges # 5 initial, minus 1 from first cast, plus 0 refund = 4? 
        # Wait, inside cast it checks if killed. If not killed, no refund.
        # So charges should be 4 if we didn't call pay_costs. 
        # Actually my setUp sets cur_charges to 5.
        # cast() doesn't subtract charges, only refunds.
        # So after first cast, charges is still 5.
        
        self.spell.cur_charges = 5
        
        # When
        list(self.spell.cast(1, 2)) # Second cast kills
        
        # Then
        self.assertFalse(self.enemy.is_alive())
        # Should only have refunded once (from the old sigil's on_death)
        # So 5 -> 6.
        self.assertEqual(self.spell.cur_charges, 6)

if __name__ == "__main__":
    unittest.main()
