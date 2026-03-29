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

from Game import Game
from Level import Level, Point, Tags, TEAM_PLAYER, TEAM_ENEMY
from Unit import Unit
from Spells import FireballSpell, MagicMissile
from Prop import Portal
from LevelGen import LevelGenerator
from Item import PassAction

class TestSpellAndLevelMechanics(unittest.TestCase):

    def setUp(self):
        self.level = Level(15, 15)
        self.player = Unit()
        self.player.name = "Player"
        self.player.is_player_controlled = True
        self.player.team = TEAM_PLAYER
        self.player.max_hp = 100
        self.player.cur_hp = 100
        self.level.add_obj(self.player, 5, 5)
        self.level.player_unit = self.player

    def test_given_player_when_learning_spell_then_spell_in_inventory(self):
        # Given: A player with no spells
        self.assertEqual(len(self.player.spells), 0)
        
        # When: The player learns Fireball
        spell = FireballSpell()
        self.player.add_spell(spell)
        
        # Then: Fireball is in the player's spell list
        self.assertEqual(len(self.player.spells), 1)
        self.assertEqual(self.player.spells[0].name, "Fireball")

    def test_given_magic_missile_when_cast_then_target_damaged(self):
        # Given: An enemy at (7, 5) and the player having Magic Missile
        enemy = Unit()
        enemy.max_hp = 20
        enemy.cur_hp = 20
        enemy.team = TEAM_ENEMY
        self.level.add_obj(enemy, 7, 5)
        
        spell = MagicMissile()
        self.player.add_spell(spell)
        
        # When: The player casts Magic Missile on the enemy
        self.level.requested_action = PassAction()
        self.level.act_cast(self.player, spell, 7, 5)
        self.level.advance(full_turn=True)
        
        # Then: The enemy has taken damage
        self.assertLess(enemy.cur_hp, 20)

    def test_given_fireball_when_cast_then_area_damaged(self):
        # Given: Multiple enemies within Fireball's radius
        enemy1 = Unit()
        enemy1.max_hp = 20
        enemy1.cur_hp = 20
        enemy1.team = TEAM_ENEMY
        self.level.add_obj(enemy1, 8, 8)
        
        enemy2 = Unit()
        enemy2.max_hp = 20
        enemy2.cur_hp = 20
        enemy2.team = TEAM_ENEMY
        self.level.add_obj(enemy2, 9, 8)
        
        spell = FireballSpell()
        self.player.add_spell(spell)
        
        # When: Fireball is cast at (8, 8)
        self.level.requested_action = PassAction()
        self.level.act_cast(self.player, spell, 8, 8)
        self.level.advance(full_turn=True)
        
        # Then: Both enemies are damaged
        self.assertLess(enemy1.cur_hp, 20)
        self.assertLess(enemy2.cur_hp, 20)

    def test_given_portal_when_entered_then_level_transitions(self):
        # Given: A game with a player and an active portal
        game = Game(generate_level=False)
        # Ensure we have a level and player
        if not game.cur_level:
            game.cur_level = Level(10, 10)
        level = game.cur_level
        player = game.p1
        if not player.level:
            level.add_obj(player, 1, 1)
        level.player_unit = player
        
        # Create a mock level gen params for the portal
        params = LevelGenerator(2)
        portal = Portal(params)
        level.add_prop(portal, 2, 2)
        portal.unlock()
        
        # When: The player enters the portal
        level.cur_portal = portal
        game.enter_portal()
        
        # Then: The game is in deploying state and has a next_level
        self.assertTrue(game.deploying)
        self.assertIsNotNone(game.next_level)
        
        # When: The player deploys into the new level
        old_level = game.cur_level
        game.try_deploy(5, 5)
        
        # Then: The current level has changed
        self.assertNotEqual(game.cur_level, old_level)
        self.assertEqual(game.cur_level.player_unit, player)
        self.assertEqual(player.x, 5)
        self.assertEqual(player.y, 5)

    def test_given_mock_spell_when_cast_instant_then_effects_applied_immediately(self):
        from Spells import Spell
        
        class MockYieldingSpell(Spell):
            def __init__(self):
                Spell.__init__(self)
                self.name = "Mock Yielding Spell"
                self.range = 5
                self.effects_applied = 0
            def can_cast(self, x, y):
                return True
            def cast(self, x, y):
                for _ in range(3):
                    self.effects_applied += 1
                    yield

        spell = MockYieldingSpell()
        self.player.add_spell(spell)
        
        # When: cast with instant=True
        self.level.act_cast(self.player, spell, 5, 5, instant=True)
        
        # Then: the generator was fully consumed and effects applied instantly
        self.assertEqual(spell.effects_applied, 3)
        self.assertEqual(len(self.level.active_spells), 0)

    def test_given_mock_spell_when_cast_not_instant_then_queued(self):
        from Spells import Spell
        
        class MockYieldingSpell(Spell):
            def __init__(self):
                Spell.__init__(self)
                self.name = "Mock Yielding Spell"
                self.range = 5
                self.effects_applied = 0
            def can_cast(self, x, y):
                return True
            def cast(self, x, y):
                for _ in range(3):
                    self.effects_applied += 1
                    yield

        spell = MockYieldingSpell()
        self.player.add_spell(spell)
        
        # When: cast with instant=False (default)
        self.level.act_cast(self.player, spell, 5, 5, instant=False)
        
        # Then: the generator was queued and NOT consumed yet
        self.assertEqual(spell.effects_applied, 0)
        self.assertEqual(len(self.level.active_spells), 1)

if __name__ == "__main__":
    unittest.main()
