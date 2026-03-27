import sys
import os
import unittest
from unittest.mock import MagicMock, patch

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
_root_dir = os.path.dirname(_src_dir)

# Add root for RiftWizard2.py
if _root_dir not in sys.path:
    sys.path.append(_root_dir)

for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

# Mock pygame and dill BEFORE importing RiftWizard2
mock_pygame = MagicMock()
sys.modules['pygame'] = mock_pygame
sys.modules['pygame.locals'] = MagicMock()
sys.modules['dill'] = MagicMock()
sys.modules['SteamAdapter'] = MagicMock()

# Clear cached modules to ensure they pick up the mock
_to_clear = ['UIConstants', 'RiftWizard2', 'sprite', 'visual_effects', 'image_utils']
for mod in _to_clear:
    if mod in sys.modules:
        del sys.modules[mod]

import RiftWizard2
from Level import Point
import UIConstants

class TestInputHandling(unittest.TestCase):

    def setUp(self):
        # print(f"DEBUG: RENDER_WIDTH={UIConstants.RENDER_WIDTH}, RENDER_HEIGHT={UIConstants.RENDER_HEIGHT}")
        # Reset mock pygame to clear state between tests
        mock_pygame.reset_mock()
        
        # Mock display info and modes
        mock_pygame.display.list_modes.return_value = [(1920, 1080), (1600, 900), (1366, 768)]
        mock_info = MagicMock()
        mock_info.current_w = 1920
        mock_info.current_h = 1080
        mock_pygame.display.Info.return_value = mock_info

        # Instantiate PyGameView with mocked dependencies
        with patch('RiftWizard2.pygame.display.set_mode'), \
             patch('RiftWizard2.pygame.image.load'), \
             patch('RiftWizard2.pygame.font.Font'), \
             patch('RiftWizard2.pygame.mixer.Sound'), \
             patch('RiftWizard2.pygame.mixer.Channel'), \
             patch('RiftWizard2.pickle.load', return_value={}): # Mock options loading
            self.view = RiftWizard2.PyGameView()
            
        self.view.game = MagicMock()
        self.view.game.p1.x = 5
        self.view.game.p1.y = 5
        self.view.game.p1.spells = []
        self.view.game.p1.items = []
        self.view.game.deploying = False
        self.view.game.gameover = False
        self.view.events = []
        self.view.cur_spell = None
        self.view.can_execute_inputs = MagicMock(return_value=True)
        self.view.get_mouse_level_point = MagicMock(return_value=Point(6, 6))
        self.view.get_mouse_rel = MagicMock(return_value=(0, 0))
        self.view.mouse_dx = 0
        self.view.mouse_dy = 0
        self.view.h_margin = 100
        self.view.path = []
        self.view.fast_forward = False
        self.view.path_delay = 0
        self.view.gameover_frames = 0
        self.view.gameover_tiles = []
        self.view.cast_fail_frames = 0
        self.view.deploy_target = None
        
        # Mock action methods to avoid UI side effects
        self.view.try_move = MagicMock()
        self.view.deploy = MagicMock()
        self.view.choose_spell = MagicMock()
        self.view.open_shop = MagicMock()
        self.view.open_char_sheet = MagicMock()
        self.view.open_options = MagicMock()
        self.view.open_combat_log = MagicMock()
        self.view.play_sound = MagicMock()
        self.view.make_level_screenshot = MagicMock()
        self.view.abort_cur_spell = MagicMock()
        self.view.cast_cur_spell = MagicMock()

    def test_given_view_when_up_key_pressed_then_try_move_called_with_up_direction(self):
        # Given
        # Simulate pressing UP key
        mock_event = MagicMock()
        mock_event.type = RiftWizard2.pygame.KEYDOWN
        # Key binds for UP include pygame.K_UP
        mock_event.key = RiftWizard2.pygame.K_UP
        self.view.events = [mock_event]
        
        # Mock key pressed to return False for modifiers
        RiftWizard2.pygame.key.get_pressed.return_value = [False] * 1000
        
        # When
        self.view.try_move = MagicMock()
        self.view.process_level_input()
        
        # Then
        # Verify try_move was called with (0, -1)
        # Note: process_level_input calls self.try_move(movedir)
        self.view.try_move.assert_called_with(Point(0, -1))

    def test_given_view_when_space_key_pressed_then_game_try_pass_called(self):
        # Given
        mock_event = MagicMock()
        mock_event.type = RiftWizard2.pygame.KEYDOWN
        mock_event.key = RiftWizard2.pygame.K_SPACE
        self.view.events = [mock_event]
        RiftWizard2.pygame.key.get_pressed.return_value = [False] * 1000
        
        # When
        self.view.process_level_input()
        
        # Then
        self.view.game.try_pass.assert_called_once()

    def test_given_view_when_mouse_clicked_on_adjacent_tile_then_try_move_called_with_correct_direction(self):
        # Given
        # Simulate left click on adjacent tile
        click_event = MagicMock()
        click_event.type = RiftWizard2.pygame.MOUSEBUTTONDOWN
        click_event.button = RiftWizard2.pygame.BUTTON_LEFT
        self.view.events = [click_event]
        
        # Mock mouse pos and margins to simulate clicking map
        self.view.get_mouse_pos = MagicMock(return_value=(500, 500))
        self.view.h_margin = 100
        self.view.get_mouse_level_point = MagicMock(return_value=Point(5, 6))
        
        # Pathfinding should return a path to the tile
        self.view.game.cur_level.find_path.return_value = [Point(5, 6)]
        self.view.game.cur_level.units = [] # No enemies to allow pathing logic
        
        # When
        self.view.try_move = MagicMock()
        self.view.process_level_input() # Processes click, sets self.path
        self.view.process_level_input() # Processes self.path, calls try_move
        
        # Then
        self.view.try_move.assert_called_with(Point(0, 1))

if __name__ == "__main__":
    unittest.main()
