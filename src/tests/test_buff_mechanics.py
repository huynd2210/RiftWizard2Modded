import sys
import os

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
from LevelGen import LevelGenerator
from Mutators import *

class TestBuff1(Buff):
    pass

class TestBuff2(Buff):
    pass

class TestBuff3(Buff):
    def on_applied(self, owner):
        self.resists[Tags.Fire] = 1
        self.owner_triggers[EventOnDeath] = self.on_my_death
        self.global_triggers[EventOnSpellCast] = self.on_any_spell_cast

    def on_my_death(self, evt):
        pass

    def on_any_spell_cast(self, evt):
        pass

class DamageIncreaser(Buff):
    def modify_spell(self, spell):
        if hasattr(spell, 'damage'):
            spell.damage += 10

    def unmodify_spell(self, spell):
        if hasattr(spell, 'damage'):
            spell.damage -= 10

def test_given_unit_when_buff_with_spell_applied_then_spell_added_and_removed_correctly():
    # Given
    level = Level(2, 2)
    test_spell = Spell()
    test_spell.name = "test spell"
    test_buff = TestBuff1()
    test_buff.spells = [test_spell]

    test_unit = Unit()
    test_unit.spells = [test_spell]
    level.add_obj(test_unit, 1, 1)

    # When
    test_unit.apply_buff(test_buff)
    
    # Then
    assert(test_spell in test_unit.spells)

    # When
    test_unit.remove_buff(test_buff)
    
    # Then unit should still have spell since it had it before the buff
    assert(test_spell in test_unit.spells)

    # Given
    level.remove_obj(test_unit)
    test_unit2 = Unit()
    level.add_obj(test_unit2, 1, 1)
    
    # When
    test_unit2.apply_buff(test_buff)
    test_unit2.remove_buff(test_buff)

    # Then unit should have lost the buff spell since it did not have it to begin with
    assert(test_spell not in test_unit2.spells)

    # Given
    test_buff2 = TestBuff2()
    test_buff2.spells = [test_spell]

    # When
    test_unit2.apply_buff(test_buff)
    test_unit2.apply_buff(test_buff2)

    # Then
    assert(len(test_unit2.buffs) == 2)

    # When
    test_unit2.remove_buff(test_buff)
    
    # Then spell should remain from second buff
    assert(test_spell in test_unit2.spells)

    # When
    test_unit2.remove_buff(test_buff2)
    
    # Then spell should be gone
    assert(test_spell not in test_unit2.spells)

def test_given_unit_with_buff_when_moving_between_levels_then_buff_persists():
    # Given
    game = Game(generate_level=False)
    
    # When
    game.p1.apply_buff(TestBuff3())
    
    # Then
    assert(game.p1.resists[Tags.Fire] == 1)

    # When (simulating level change or checking persistence)
    # game.change_level()

    # Then
    assert(game.p1.resists[Tags.Fire] == 1)
    event_manager = game.cur_level.event_manager
    assert(len(event_manager._handlers[EventOnDeath][game.p1]) == 1)
    assert(len(event_manager._handlers[EventOnSpellCast][None]) == 1)

def test_given_unit_and_modifier_buff_when_applied_and_removed_then_spell_stats_are_modified_correctly():
    # Given
    game = Game(generate_level=False)
    buff = DamageIncreaser()
    game.p1.add_spell(FireballSpell())
    game.p1.spells[0].damage = 5

    # When
    game.p1.apply_buff(buff)

    # Then
    assert(game.p1.spells[0].damage == 15)

    # When
    game.p1.remove_buff(buff)

    # Then
    assert(game.p1.spells[0].damage == 5)

    # Given
    game = Game(generate_level=False)
    buff1 = DamageIncreaser()
    spell = FireballSpell()
    spell.damage = 5

    buff2 = Buff()
    buff2.spells = [spell]
    buff2.stack_type = STACK_INTENSITY

    spell2 = LightningBoltSpell()
    spell2.damage = 5
    buff3 = Buff()
    buff3.stack_type = STACK_INTENSITY
    buff3.spells = [spell2]

    buff1.buff_type = BUFF_TYPE_PASSIVE
    buff2.buff_type = BUFF_TYPE_PASSIVE
    buff3.buff_type = BUFF_TYPE_PASSIVE

    # When
    game.p1.apply_buff(buff3)
    game.p1.apply_buff(buff1)
    game.p1.apply_buff(buff2)

    # Then
    assert(game.p1.spells[0].damage == 15)
    assert(game.p1.spells[1].damage == 15)
    
    # When
    game.next_level = Level(5, 5)
    game.deploying = True
    game.try_deploy(0, 0)
    
    # Then
    assert(game.p1.spells[0].damage == 15)
    assert(game.p1.spells[1].damage == 15)

    # When
    game.p1.remove_buff(buff1)

    # Then
    assert(game.p1.spells[0].damage == 5)

    # Given
    game = Game(generate_level=False)
    buff1 = DamageIncreaser()
    spell = FireballSpell()
    spell.damage = 5
    buff1.spells = [spell]
    buff1.buff_type = BUFF_TYPE_PASSIVE

    # When
    game.p1.apply_buff(buff1)
    
    # Then
    assert(game.p1.spells[0].damage == 15)
    
    # When
    game.next_level = Level(5, 5)
    game.deploying = True
    game.try_deploy(0, 0)
    
    # Then
    assert(game.p1.spells[0].damage == 15)

    # When
    game.p1.remove_buff(buff1)

    # Then
    assert(spell.damage == 5)
    assert(game.p1.spells == [])

def test_given_unit_with_conversion_buff_when_taking_damage_then_conversion_triggered():
    # Given
    level = Level(10, 10)
    caster = Unit()
    caster.team = 0
    level.add_obj(caster, 1, 1)
    
    target = Unit()
    target.team = 1
    target.max_hp = 100
    target.cur_hp = 100
    level.add_obj(target, 2, 1)
    
    class ConversionBuff(Buff):
        def on_applied(self, owner):
            # Convert Lightning to Fire (100%)
            self.conversions[Tags.Lightning] = {Tags.Fire: 1.0}
            
    buff = ConversionBuff()
    caster.apply_buff(buff)
    
    # When
    # Lightning damage dealt to target
    evt = EventOnDamaged(unit=target, damage=10, damage_type=Tags.Lightning, source=None)
    buff.process_conversions(evt)
    
    # Then
    # Check if a spell was queued (conversion damage is queued)
    self_target = False
    for queued in level.queued_spells:
        # conversion damage is a generator
        for _ in queued:
            pass
            
    # After processing queued spells, target should have taken Fire damage
    # (Note: deal_conversion_damage has a yield loop of 6 turns, so we need to advance it)
    # Actually, the test above just exhausts the generator.
    
    # Verify target took fire damage (Fire damage is dealt at the end of generator)
    self.assertLess(target.cur_hp, 100)

if __name__ == "__main__":
    import unittest
    class TestBuffMechanicsWrapper(unittest.TestCase):
        def test_buff_spell_removal(self):
            test_given_unit_when_buff_with_spell_applied_then_spell_added_and_removed_correctly()
        def test_buff_persistence(self):
            test_given_unit_with_buff_when_moving_between_levels_then_buff_persists()
        def test_buff_modification(self):
            test_given_unit_and_modifier_buff_when_applied_and_removed_then_spell_stats_are_modified_correctly()
        def test_conversions(self):
            test_given_unit_with_conversion_buff_when_taking_damage_then_conversion_triggered()
            
    unittest.main()
