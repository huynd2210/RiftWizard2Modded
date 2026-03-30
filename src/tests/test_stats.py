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

import SteamAdapter

class TestKillCount(unittest.TestCase):

    def setUp(self):
        self.original_stats = SteamAdapter.stats.copy()
        SteamAdapter.stats['kills'] = {}
        
    def tearDown(self):
        SteamAdapter.stats = self.original_stats
        
    def test_given_no_kills_when_checking_count_then_returns_zero(self):
        self.assertEqual(SteamAdapter.get_kill_count("Goblin"), 0)
        
    def test_given_kill_recorded_when_checking_count_then_returns_one(self):
        SteamAdapter.record_kill("Goblin")
        self.assertEqual(SteamAdapter.get_kill_count("Goblin"), 1)
        
    def test_given_multiple_kills_recorded_when_checking_count_then_returns_correct_number(self):
        SteamAdapter.record_kill("Orc")
        SteamAdapter.record_kill("Orc")
        SteamAdapter.record_kill("Goblin")
        self.assertEqual(SteamAdapter.get_kill_count("Orc"), 2)
        self.assertEqual(SteamAdapter.get_kill_count("Goblin"), 1)
        
if __name__ == "__main__":
    unittest.main()
