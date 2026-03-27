import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
_root_dir = os.path.dirname(_src_dir)

# Add subdirectories to sys.path to allow flat imports from the src directory
for _sub in ['engine', 'content', 'ui', 'view/rendering']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

if _src_dir not in sys.path:
    sys.path.append(_src_dir)

# Also add the root for RiftWizard2.py if needed
if _root_dir not in sys.path:
    sys.path.append(_root_dir)

# Mock pygame to avoid window creation and other dependencies
mock_pygame = MagicMock()
sys.modules['pygame'] = mock_pygame
sys.modules['pygame.locals'] = MagicMock()
sys.modules['SteamAdapter'] = MagicMock()
sys.modules['steamworks'] = MagicMock()

import UIConstants
from engine.Game import Game
import ui.sprite as ui_sprite
import view.rendering.sprite as rendering_sprite
from CommonContent import SimpleMeleeAttack

class TestBugRegressions(unittest.TestCase):

    def test_uiconstants_initialization(self):
        """1. UIConstants initialization: Verify constants are defined."""
        # Given: UIConstants module is imported
        # When: We check for specific constants
        # Then: They should be defined
        self.assertTrue(hasattr(UIConstants, 'idle_frame'), "idle_frame should be defined in UIConstants")
        self.assertTrue(hasattr(UIConstants, 'idle_subframe'), "idle_subframe should be defined in UIConstants")
        self.assertTrue(hasattr(UIConstants, 'cloud_frame_clock'), "cloud_frame_clock should be defined in UIConstants")
        self.assertTrue(hasattr(UIConstants, 'COLOR_LAIR_PRIMARY'), "COLOR_LAIR_PRIMARY should be defined in UIConstants")
        self.assertTrue(hasattr(UIConstants, 'COLOR_LAIR_SECONDARY'), "COLOR_LAIR_SECONDARY should be defined in UIConstants")

    def test_game_on_loaded_robustness(self):
        """2. Game.on_loaded robustness: Verify missing attributes are initialized."""
        # Given: A Game object missing certain attributes
        # We need a Level mock for cur_level
        with patch('engine.Game.LevelGenerator.make_level', return_value=MagicMock()):
            game = Game(generate_level=False)
        
        if hasattr(game, 'rift_rerolls'): del game.rift_rerolls
        if hasattr(game, 'recent_upgrades'): del game.recent_upgrades
        if hasattr(game, 'total_turns'): del game.total_turns
        if hasattr(game, 'victory_evt'): del game.victory_evt
        
        # When: on_loaded is called
        with patch('os.path.exists', return_value=True), \
             patch('os.mkdir'), \
             patch('os.path.dirname', return_value='save_dir'), \
             patch('os.path.split', return_value=('save_dir', '1')):
            game.cur_level = MagicMock()
            game.level_num = 1
            game.on_loaded('saves/1/game.dat')
            
        # Then: Attributes should be initialized
        self.assertEqual(game.rift_rerolls, 0, "rift_rerolls should be initialized to 0")
        self.assertEqual(game.recent_upgrades, [], "recent_upgrades should be initialized to []")
        self.assertEqual(game.total_turns, 0, "total_turns should be initialized to 0")
        self.assertEqual(game.victory_evt, False, "victory_evt should be initialized to False")

    def test_unitsprite_nameerrors_ui(self):
        """3. UnitSprite NameErrors (ui.sprite): Verify on_attack/on_damaged work without NameError."""
        # Given: UnitSprite and necessary mocks
        unit = MagicMock()
        unit.level = MagicMock()
        sheet = MagicMock()
        view = MagicMock()
        sheet.anim_lengths = {ui_sprite.ANIM_ATTACK: 1}
        
        sprite = ui_sprite.UnitSprite(unit, sheet, view)
        
        # When/Then: Calling on_attack and on_damaged should not raise NameError
        evt = MagicMock()
        evt.spell.animate = True
        evt.spell = SimpleMeleeAttack()
        
        with patch('RiftWizard2.main_view', create=True):
            try:
                sprite.on_attack(evt)
                sprite.on_damaged(evt)
            except NameError as e:
                self.fail(f"ui.sprite.UnitSprite raised NameError: {e}")
            except Exception as e:
                # Other exceptions are fine as long as they aren't NameError
                # since we are mocking heavily
                pass

    def test_unitsprite_nameerrors_rendering(self):
        """3. UnitSprite NameErrors (view.rendering.sprite): Verify on_attack/on_damaged work without NameError."""
        # Given: UnitSprite and necessary mocks
        unit = MagicMock()
        unit.level = MagicMock()
        sheet = MagicMock()
        view = MagicMock()
        sheet.anim_lengths = {rendering_sprite.ANIM_ATTACK: 1}
        
        sprite = rendering_sprite.UnitSprite(unit, sheet, view)
        
        # When/Then: Calling on_attack and on_damaged should not raise NameError
        evt = MagicMock()
        evt.spell.animate = True
        evt.spell = SimpleMeleeAttack()
        
        with patch('RiftWizard2.main_view', create=True):
            try:
                sprite.on_attack(evt)
                sprite.on_damaged(evt)
            except NameError as e:
                self.fail(f"view.rendering.sprite.UnitSprite raised NameError: {e}")
            except Exception as e:
                pass

    def test_riftwizard2_draw_title_logic(self):
        """4. RiftWizard2.draw_title logic: Verify SIZE constant is expected."""
        # Given: The RiftWizard2 module constants (imported from UIConstants)
        # When: We check the value of SIZE
        current_size = UIConstants.SIZE
        
        # Then: It should be one of SIZE_LARGE, SIZE_MED, SIZE_SMALL
        # This ensures RiftWizard2.draw_title positioning variables are always assigned
        expected_sizes = [UIConstants.SIZE_SMALL, UIConstants.SIZE_MED, UIConstants.SIZE_LARGE]
        self.assertIn(current_size, expected_sizes, f"SIZE {current_size} is not one of {expected_sizes}")

if __name__ == '__main__':
    unittest.main()
