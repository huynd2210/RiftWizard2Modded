import unittest
import os
import sys

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Level import Level, Tags, Point
from Unit import Unit
from CommonContent import SimpleMeleeAttack, SimpleRangedAttack, champion, monster_spawner
from Buff import Buff

class TestCommonContent(unittest.TestCase):

    def setUp(self):
        self.level = Level(15, 15)
        self.caster = Unit()
        self.caster.name = "Caster"
        self.caster.max_hp = 100
        self.caster.cur_hp = 100
        self.caster.team = 0
        self.level.add_obj(self.caster, 5, 5)

    def test_given_simple_melee_attack_when_cast_then_target_damaged(self):
        # Given
        target = Unit()
        target.max_hp = 20
        target.cur_hp = 20
        target.team = 1
        self.level.add_obj(target, 6, 5)
        
        melee_attack = SimpleMeleeAttack(damage=10)
        melee_attack.caster = self.caster
        
        # When
        melee_attack.cast_instant(6, 5)
        
        # Then
        self.assertEqual(target.cur_hp, 10)

    def test_given_simple_melee_attack_with_trample_when_cast_then_target_moved(self):
        # Given
        target = Unit()
        target.max_hp = 20
        target.cur_hp = 20
        target.team = 1
        self.level.add_obj(target, 6, 5)
        
        # Ensure target can teleport/be moved
        self.assertTrue(target.can_teleport())
        
        melee_attack = SimpleMeleeAttack(damage=1, trample=True)
        melee_attack.caster = self.caster
        
        # When
        melee_attack.cast_instant(6, 5)
        
        # Then
        # Caster should have moved to (6, 5)
        self.assertEqual(self.caster.x, 6)
        self.assertEqual(self.caster.y, 5)
        # Target should have been pushed away from (6, 5)
        self.assertNotEqual((target.x, target.y), (6, 5))

    def test_given_simple_ranged_attack_with_radius_when_cast_then_area_damaged(self):
        # Given
        target1 = Unit()
        target1.max_hp = 20
        target1.cur_hp = 20
        target1.team = 1
        self.level.add_obj(target1, 10, 5)
        
        target2 = Unit()
        target2.max_hp = 20
        target2.cur_hp = 20
        target2.team = 1
        self.level.add_obj(target2, 11, 5)
        
        ranged_attack = SimpleRangedAttack(damage=10, radius=2)
        ranged_attack.caster = self.caster
        
        # When
        for _ in ranged_attack.cast(10, 5):
            pass
            
        # Then
        self.assertLess(target1.cur_hp, 20)
        self.assertLess(target2.cur_hp, 20)

    def test_given_champion_function_when_applied_then_unit_stats_boosted(self):
        # Given
        unit = Unit()
        unit.max_hp = 10
        unit.name = "Knight"
        
        # When
        champion(unit)
        
        # Then
        self.assertEqual(unit.max_hp, 40)
        self.assertIn("Champion", unit.name)
        self.assertIn("champion", unit.asset_name)

    def test_given_monster_spawner_when_created_then_has_summon_spell(self):
        # Given
        def dummy_spawn():
            u = Unit()
            u.name = "Dummy"
            return u
            
        # When
        spawner = monster_spawner(dummy_spawn)
        
        # Then
        self.assertTrue(spawner.is_lair)
        self.assertTrue(any("Summon Dummy" in s.name for s in spawner.spells))

if __name__ == "__main__":
    unittest.main()
