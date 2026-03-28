import unittest
import os
import sys
from collections import namedtuple

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Event import EventHandler

# Mock UI object
class MockUISprite:
    def __init__(self):
        self.called = False
    def on_event(self, evt):
        self.called = True

# Mock UI module behavior
MockUISprite.__module__ = 'ui.sprite'

class TestEventHandlers(unittest.TestCase):

    def test_given_event_handler_when_event_raised_then_entity_and_global_handlers_called(self):
        # Given
        handler_system = EventHandler()
        TestEvent = namedtuple("TestEvent", "data")
        
        global_called = []
        entity_called = []
        
        def global_handler(evt):
            global_called.append(evt.data)
            
        def entity_handler(evt):
            entity_called.append(evt.data)
            
        entity = "some_entity"
        handler_system.register_global_trigger(TestEvent, global_handler)
        handler_system.register_entity_trigger(TestEvent, entity, entity_handler)
        
        # When
        event = TestEvent(data="test_data")
        handler_system.raise_event(event, entity=entity)
        
        # Then
        self.assertIn("test_data", global_called)
        self.assertIn("test_data", entity_called)

    def test_given_event_handler_when_state_captured_then_ui_handlers_excluded(self):
        # Given
        handler_system = EventHandler()
        TestEvent = namedtuple("TestEvent", "data")
        
        ui_obj = MockUISprite()
        
        def normal_handler(evt):
            pass
            
        handler_system.register_global_trigger(TestEvent, normal_handler)
        handler_system.register_global_trigger(TestEvent, ui_obj.on_event)
        
        # When
        state = handler_system.__getstate__()
        new_handlers = state['_handlers']
        
        # Then
        handlers = new_handlers[TestEvent][None]
        self.assertEqual(len(handlers), 1)
        self.assertEqual(handlers[0], normal_handler)
        # UI handler should be excluded
        self.assertNotIn(ui_obj.on_event, handlers)

if __name__ == "__main__":
    unittest.main()
