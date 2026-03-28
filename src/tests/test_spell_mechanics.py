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

from Level import Level, Point, Tags
from Game import Unit
from Spells import FireballSpell

class TestSpellMechanics(unittest.TestCase):

    def setUp(self):
        self.level = Level(15, 15)
        self.caster = Unit()
        self.caster.name = "Caster"
        self.caster.max_hp = 100
        self.caster.cur_hp = 100
        self.level.add_obj(self.caster, 5, 5)
        
        self.spell = FireballSpell()
        self.caster.add_spell(self.spell)

    def test_given_fireball_spell_when_initialized_then_attributes_are_correct(self):
        # Given / When
        # (Spell initialized in setUp)
        
        # Then
        self.assertEqual(self.spell.name, "Fireball")
        self.assertIn(Tags.Fire, self.spell.tags)
        self.assertGreater(self.spell.range, 0)

    def test_given_spell_when_checking_cast_range_then_returns_correct_can_cast_status(self):
        # Given / When
        # (Spell and caster initialized in setUp)
        
        # Then
        # Target within range
        self.assertTrue(self.spell.can_cast(5, 10))
        # Target out of range
        self.assertFalse(self.spell.can_cast(5, 14))

    def test_given_target_unit_when_spell_cast_on_target_then_target_takes_damage(self):
        # Given
        target_unit = Unit()
        target_unit.name = "Target"
        target_unit.max_hp = 20
        target_unit.cur_hp = 20
        self.level.add_obj(target_unit, 5, 8)
        
        # Initial HP
        self.assertEqual(target_unit.cur_hp, 20)
        
        # When
        # Cast spell (Fireball is a generator)
        for _ in self.spell.cast(5, 8):
            pass
            
        # Then
        # Target should have taken damage
        self.assertLess(target_unit.cur_hp, 20)

    def test_given_multiple_units_in_radius_when_spell_cast_then_all_units_in_radius_take_damage(self):
        # Given
        # Center target
        self.level.add_obj(Unit(), 5, 8)
        # Adjacent target (within radius 2)
        side_unit = Unit()
        side_unit.max_hp = 20
        side_unit.cur_hp = 20
        self.level.add_obj(side_unit, 6, 8)
        
        # When
        for _ in self.spell.cast(5, 8):
            pass
            
        # Then
        self.assertLess(side_unit.cur_hp, 20)

    def test_given_spell_with_charges_when_spell_cast_then_charges_are_decremented(self):
        # Given
        initial_charges = self.spell.cur_charges
        
        # When
        # Cast spell through act_cast to handle costs
        self.level.act_cast(self.caster, self.spell, 5, 8)
        
        # Then
        # Charges should be reduced
        self.assertEqual(self.spell.cur_charges, initial_charges - 1)

    def test_given_spell_with_hp_cost_when_cast_then_caster_hp_reduced(self):
        # Given
        self.spell.hp_cost = 10
        initial_hp = self.caster.cur_hp
        
        # When
        self.level.act_cast(self.caster, self.spell, 5, 8)
        
        # Then
        self.assertEqual(self.caster.cur_hp, initial_hp - 10)

if __name__ == "__main__":
    unittest.main()
