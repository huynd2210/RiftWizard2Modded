import sys
import os
import unittest
import math

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Level import Level, Point, Burst, Bolt, BurstConeParams

class TestAoEMechanics(unittest.TestCase):

    def setUp(self):
        self.level = Level(25, 25)

    def test_given_burst_effect_when_collected_then_includes_points_within_radius(self):
        # Given: A burst effect with radius 2 at (10, 10)
        origin = Point(10, 10)
        radius = 2
        burst = Burst(self.level, origin, radius)
        
        # When: The burst points are collected
        points = []
        for stage in burst:
            for p in stage:
                points.append(p)
        
        # Then: The burst includes points within radius and excludes those beyond
        self.assertIn(Point(10, 10), points)
        self.assertIn(Point(11, 10), points)
        self.assertIn(Point(10, 11), points)
        self.assertIn(Point(11, 11), points)
        self.assertNotIn(Point(13, 10), points)

    def test_given_bolt_effect_when_collected_then_path_includes_intermediate_points(self):
        # Given: A bolt effect from (5, 5) to (10, 5)
        start = Point(5, 5)
        end = Point(10, 5)
        bolt = Bolt(self.level, start, end)
        
        # When: The bolt points are collected
        points = list(bolt)
        
        # Then: The bolt path includes intermediate and end points, excluding the start
        self.assertNotIn(Point(5, 5), points)
        self.assertIn(Point(6, 5), points)
        self.assertIn(Point(7, 5), points)
        self.assertIn(Point(10, 5), points)

    def test_given_cone_effect_when_collected_then_includes_points_within_sweep(self):
        # Given: A 45-degree cone from (10, 10) targeting (13, 10)
        origin = Point(10, 10)
        target = Point(13, 10)
        radius = 5
        angle = math.pi / 4.0
        burst = Burst(self.level, origin, radius, burst_cone_params=BurstConeParams(target, angle))
        
        # When: The cone points are collected
        points = []
        for stage in burst:
            for p in stage:
                points.append(p)
        
        # Then: The cone includes points within its angular sweep and excludes others
        self.assertIn(Point(11, 10), points)
        self.assertNotIn(Point(10, 5), points)
        self.assertNotIn(Point(10, 15), points)

    def test_given_burst_with_wall_when_collected_then_excludes_wall_tile(self):
        # Given: A burst at (10, 10) and a wall at (11, 10)
        origin = Point(10, 10)
        radius = 3
        self.level.make_wall(11, 10)
        burst = Burst(self.level, origin, radius)
        
        # When: The burst points are collected
        points = []
        for stage in burst:
            for p in stage:
                points.append(p)
        
        # Then: The burst includes the origin but excludes the wall tile
        self.assertIn(Point(10, 10), points)
        self.assertNotIn(Point(11, 10), points)

if __name__ == "__main__":
    unittest.main()
