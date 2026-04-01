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
from Upgrades import Electrocute
from spells.ElectrocuteSkill import ElectrocuteTracker

class TestElectrocute(unittest.TestCase):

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
        
        self.skill = Electrocute()
        self.skill.owner = self.player
        self.player.apply_buff(self.skill)

    def test_given_three_damage_instances_in_one_turn_then_proc(self):
        # When
        for _ in range(3):
            dummy_spell = Spell()
            dummy_spell.owner = self.player
            self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        
        # Then
        # 3 initial damage + 20 lightning proc = 23 damage total
        self.assertEqual(self.enemy.cur_hp, 77)
        tracker = self.enemy.get_buff(ElectrocuteTracker)
        self.assertEqual(tracker.cooldown_until, self.level.turn_no + 6)

    def test_given_three_damage_instances_over_three_turns_then_proc(self):
        # Turn 0
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        self.level.turn_no += 1
        # Turn 1
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        self.level.turn_no += 1
        # Turn 2
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        
        # Then
        self.assertEqual(self.enemy.cur_hp, 77)

    def test_given_three_damage_instances_over_four_turns_then_no_proc(self):
        # Turn 0
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        self.level.turn_no += 1
        # Turn 1
        self.level.turn_no += 1
        # Turn 2
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        self.level.turn_no += 1
        # Turn 3
        dummy_spell = Spell()
        dummy_spell.owner = self.player
        self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        
        # Then
        # Only 3 physical damage, no proc (Window was 3 turns, first damage was turn 0, current is 3. 3-0=3 > 2)
        self.assertEqual(self.enemy.cur_hp, 97)

    def test_given_cooldown_active_then_no_proc(self):
        # Proc first time
        for _ in range(3):
            dummy_spell = Spell()
            dummy_spell.owner = self.player
            self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        self.assertEqual(self.enemy.cur_hp, 77)
        
        # Try to proc again immediately
        for _ in range(3):
            dummy_spell = Spell()
            dummy_spell.owner = self.player
            self.level.deal_damage(1, 2, 1, Tags.Physical, dummy_spell)
        
        # Then
        # No additional 20 damage
        self.assertEqual(self.enemy.cur_hp, 74)

if __name__ == "__main__":
    unittest.main()
