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

from Level import Level, Point
from Game import Unit

class TestPathfinding(unittest.TestCase):

    def setUp(self):
        self.level = Level(10, 10)
        self.pather = Unit()
        self.pather.name = "Pather"
        self.level.add_obj(self.pather, 1, 1)

    def test_clear_path(self):
        target = Point(5, 5)
        path = self.level.find_path(Point(1, 1), target, self.pather, pythonize=True)
        self.assertIsNotNone(path)
        self.assertGreater(len(path), 0)
        self.assertEqual(path[-1], target)

    def test_wall_obstacle(self):
        # Create a wall at (2, 1) and (2, 2) and (1, 2)
        # Block direct path from (1,1) to (3,3)
        self.level.make_wall(2, 0)
        self.level.make_wall(2, 1)
        self.level.make_wall(2, 2)
        self.level.make_wall(1, 2)
        self.level.make_wall(0, 2)
        
        target = Point(3, 3)
        path = self.level.find_path(Point(1, 1), target, self.pather, pythonize=True)
        
        # Path should exist but go around (e.g., through 0,0 or 3,0 etc)
        self.assertIsNotNone(path)
        for p in path:
            self.assertFalse(self.level.tiles[p.x][p.y].is_wall())

    def test_flying_vs_chasm(self):
        # Create a chasm line
        for i in range(10):
            self.level.make_chasm(3, i)
        
        target = Point(5, 5)
        
        # Non-flying pather
        self.pather.flying = False
        path_walk = self.level.find_path(Point(1, 1), target, self.pather, pythonize=True)
        self.assertEqual(path_walk, []) # Or None depending on library behavior, usually [] for no path in pythonize=True
        
        # Flying pather
        self.pather.flying = True
        path_fly = self.level.find_path(Point(1, 1), target, self.pather, pythonize=True)
        self.assertIsNotNone(path_fly)
        self.assertGreater(len(path_fly), 0)

    def test_unit_blocking(self):
        target = Point(1, 3)
        blocker = Unit()
        self.level.add_obj(blocker, 1, 2)
        
        # If we can't stand where the blocker is, the path should go around
        # but find_path with check_unit=False (default in path_func) allows pathing THROUGH units with a penalty
        path = self.level.find_path(Point(1, 1), target, self.pather, pythonize=True)
        self.assertIsNotNone(path)
        # Should likely go through (0,2) or (2,2) instead of (1,2) if penalty is high enough
        for p in path:
            self.assertNotEqual((p.x, p.y), (1, 2))

if __name__ == "__main__":
    unittest.main()
