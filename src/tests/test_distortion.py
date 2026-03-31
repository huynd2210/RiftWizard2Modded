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
from Spells import DistortionSpell, ChromaticSigilSpell
from spells.DistortionBuff import DistortionBuff
from spells.ChromaticSigilBuff import ChromaticSigilBuff

class TestDistortion(unittest.TestCase):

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
        
        self.spell = DistortionSpell()
        self.spell.caster = self.player
        self.spell.owner = self.player
        self.player.add_spell(self.spell)
        self.spell.cur_charges = 5

    def test_given_enemy_when_cast_distortion_then_dashes_and_deals_damage(self):
        # When - dash to (1, 3)
        list(self.spell.cast(1, 3))
        
        # Then
        self.assertEqual(self.player.x, 1)
        self.assertEqual(self.player.y, 3)
        self.assertEqual(self.enemy.cur_hp, 85) # 100 - 15
        self.assertTrue(self.player.get_buff(DistortionBuff))
        # Check mark prop at (1, 1)
        self.assertTrue(any(p.name == "Distortion Mark" and p.x == 1 and p.y == 1 for p in self.level.props))

    def test_given_mark_active_when_recast_then_returns_to_mark_and_consumes_no_charge(self):
        # Given
        list(self.spell.cast(1, 3))
        self.spell.cur_charges = 5 # Reset for test
        
        # When
        # In engine, pay_costs is called BEFORE cast
        self.spell.pay_costs()
        # Should NOT have consumed charge because buff is active
        self.assertEqual(self.spell.cur_charges, 5)
        
        # Recast should work on any tile (e.g. (9, 9))
        self.assertTrue(self.spell.can_cast(9, 9))
        list(self.spell.cast(9, 9))
        
        # Then
        self.assertEqual(self.player.x, 1)
        self.assertEqual(self.player.y, 1)
        self.assertFalse(self.player.get_buff(DistortionBuff))

    def test_given_enemy_with_sigil_when_hit_by_distortion_then_sigil_detonates(self):
        # Given
        sigil_spell = ChromaticSigilSpell()
        sigil_spell.caster = self.player
        sigil_spell.owner = self.player
        sigil_buff = ChromaticSigilBuff(sigil_spell, Tags.Fire)
        self.enemy.apply_buff(sigil_buff, 3)
        
        # When
        list(self.spell.cast(1, 3))
        
        # Then
        # 15 (Distortion) + 18 (Sigil detonation) = 33
        self.assertEqual(self.enemy.cur_hp, 67)
        self.assertFalse(self.enemy.get_buff(ChromaticSigilBuff))

    def test_given_mark_active_when_duration_expires_then_mark_removed(self):
        # Given
        list(self.spell.cast(1, 3))
        buff = self.player.get_buff(DistortionBuff)
        
        # When - advance 4 turns
        for _ in range(4):
            # simulate engine buff advancement
            # we need to copy the list because advance might remove the buff
            for b in list(self.player.buffs):
                b.advance()
            
        # Then
        self.assertFalse(self.player.get_buff(DistortionBuff))
        self.assertFalse(any(p.name == "Distortion Mark" for p in self.level.props))

    def test_given_chasm_when_checking_can_cast_then_returns_false(self):
        # Given
        self.level.make_chasm(5, 5)
        
        # Then
        self.assertFalse(self.spell.can_cast(5, 5))

if __name__ == "__main__":
    unittest.main()
