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

# Remove any patched MagicMock for modules from other test files
for _m in ['SteamAdapter', 'dill', 'steamworks']:
    if _m in sys.modules and type(sys.modules[_m]).__name__ == 'MagicMock':
        del sys.modules[_m]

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

class TestRunHistory(unittest.TestCase):

    def setUp(self):
        self.original_stats = SteamAdapter.stats.copy()
        if 'runs' not in SteamAdapter.stats:
            SteamAdapter.stats['runs'] = []
        else:
            SteamAdapter.stats['runs'] = SteamAdapter.stats['runs'].copy()
        
    def tearDown(self):
        SteamAdapter.stats = self.original_stats
        
    def test_given_no_runs_when_getting_runs_then_returns_empty_list(self):
        SteamAdapter.stats['runs'] = []
        self.assertEqual(SteamAdapter.get_runs(), [])
        
    def test_given_single_run_recorded_when_getting_runs_then_returns_run(self):
        SteamAdapter.stats['runs'] = []
        run_data = {'outcome': 'Win', 'kills': 50, 'cause_of_death': ''}
        SteamAdapter.record_run(run_data)
        runs = SteamAdapter.get_runs()
        self.assertEqual(len(runs), 1)
        self.assertEqual(runs[0]['outcome'], 'Win')
        self.assertEqual(runs[0]['kills'], 50)
        
    def test_given_many_runs_recorded_when_getting_runs_then_limits_to_50(self):
        SteamAdapter.stats['runs'] = []
        for i in range(60):
            run_data = {'outcome': 'Lose', 'kills': i, 'cause_of_death': 'Fireball'}
            SteamAdapter.record_run(run_data)
            
        runs = SteamAdapter.get_runs()
        self.assertEqual(len(runs), 50)
        # Sequence retains indices 10 through 59
        self.assertEqual(runs[0]['kills'], 10)
        self.assertEqual(runs[49]['kills'], 59)
        
if __name__ == "__main__":
    unittest.main()
