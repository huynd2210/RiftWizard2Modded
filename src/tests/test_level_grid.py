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

from Level import Level, Point, TEAM_PLAYER, TEAM_ENEMY
from Geometry import distance
from Unit import Unit


class TestGetPointsInBall(unittest.TestCase):
    """Tests for Level.get_points_in_ball geometry queries."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_radius_zero_when_querying_ball_then_returns_only_center(self):
        points = list(self.level.get_points_in_ball(5, 5, 0))
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0], Point(5, 5))

    def test_given_radius_one_when_querying_ball_then_returns_cardinal_and_center(self):
        points = list(self.level.get_points_in_ball(5, 5, 1))
        self.assertIn(Point(5, 5), points)
        self.assertIn(Point(4, 5), points)
        self.assertIn(Point(6, 5), points)
        self.assertIn(Point(5, 4), points)
        self.assertIn(Point(5, 6), points)
        # Diagonals are at distance sqrt(2) ~1.41, should be excluded with radius=1
        self.assertNotIn(Point(4, 4), points)

    def test_given_radius_1_5_when_querying_ball_then_includes_diagonals(self):
        points = list(self.level.get_points_in_ball(5, 5, 1.5))
        self.assertIn(Point(4, 4), points)
        self.assertIn(Point(6, 6), points)
        self.assertIn(Point(4, 6), points)
        self.assertIn(Point(6, 4), points)

    def test_given_ball_at_corner_when_querying_then_clamps_to_bounds(self):
        # Ball at (0, 0) with radius 2 should not produce negative coordinates
        points = list(self.level.get_points_in_ball(0, 0, 2))
        for p in points:
            self.assertGreaterEqual(p.x, 0)
            self.assertGreaterEqual(p.y, 0)

    def test_given_ball_at_edge_when_querying_then_clamps_to_bounds(self):
        # Ball at (14, 14) the max corner of a 15x15 grid
        points = list(self.level.get_points_in_ball(14, 14, 2))
        for p in points:
            self.assertLess(p.x, 15)
            self.assertLess(p.y, 15)

    def test_given_all_points_in_ball_when_checking_distance_then_within_radius(self):
        center = Point(7, 7)
        radius = 3
        points = list(self.level.get_points_in_ball(center.x, center.y, radius))
        for p in points:
            self.assertLessEqual(distance(p, center), radius)


class TestGetPointsInRect(unittest.TestCase):
    """Tests for Level.get_points_in_rect boundary behavior."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_valid_rect_when_querying_then_returns_correct_count(self):
        points = list(self.level.get_points_in_rect(2, 2, 4, 4))
        # 3x3 region: (2,2) to (4,4) inclusive
        self.assertEqual(len(points), 9)

    def test_given_rect_exceeding_bounds_when_querying_then_clamps(self):
        points = list(self.level.get_points_in_rect(-1, -1, 1, 1))
        # Should clamp to (0,0)-(1,1) = 2x2 = 4 points
        for p in points:
            self.assertGreaterEqual(p.x, 0)
            self.assertGreaterEqual(p.y, 0)


class TestGetAdjacentPoints(unittest.TestCase):
    """Tests for Level.get_adjacent_points."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_center_tile_when_querying_adjacent_then_returns_8_neighbors(self):
        # All tiles are walkable floor by default
        points = list(self.level.get_adjacent_points(Point(7, 7), filter_walkable=False))
        self.assertEqual(len(points), 8)

    def test_given_corner_tile_when_querying_adjacent_then_returns_3_neighbors(self):
        points = list(self.level.get_adjacent_points(Point(0, 0), filter_walkable=False))
        self.assertEqual(len(points), 3)

    def test_given_center_does_not_include_self(self):
        points = list(self.level.get_adjacent_points(Point(7, 7), filter_walkable=False))
        self.assertNotIn(Point(7, 7), points)


class TestGetPointsInLine(unittest.TestCase):
    """Tests for Level.get_points_in_line (Bresenham)."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_horizontal_line_when_querying_then_returns_correct_points(self):
        points = self.level.get_points_in_line(Point(2, 5), Point(8, 5), two_pass=False)
        self.assertEqual(points[0], Point(2, 5))
        self.assertEqual(points[-1], Point(8, 5))
        self.assertEqual(len(points), 7)

    def test_given_vertical_line_when_querying_then_returns_correct_points(self):
        points = self.level.get_points_in_line(Point(5, 2), Point(5, 8), two_pass=False)
        self.assertEqual(points[0], Point(5, 2))
        self.assertEqual(points[-1], Point(5, 8))
        self.assertEqual(len(points), 7)

    def test_given_same_start_and_end_when_querying_then_returns_single_point(self):
        points = self.level.get_points_in_line(Point(5, 5), Point(5, 5), two_pass=False)
        self.assertEqual(len(points), 1)
        self.assertEqual(points[0], Point(5, 5))


class TestCanSee(unittest.TestCase):
    """Tests for Level.can_see (line of sight)."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_open_floor_when_checking_los_then_can_see(self):
        self.assertTrue(self.level.can_see(2, 2, 5, 5))

    def test_given_wall_between_when_checking_los_then_cannot_see(self):
        # Place a wall between (2, 5) and (8, 5)
        self.level.tiles[5][5].can_see = False
        self.level.make_map()
        self.assertFalse(self.level.can_see(2, 5, 8, 5))

    def test_given_wall_tile_as_source_when_checking_los_then_cannot_see(self):
        self.level.tiles[2][2].can_see = False
        self.level.make_map()
        self.assertFalse(self.level.can_see(2, 2, 5, 5))


class TestCanMove(unittest.TestCase):
    """Tests for Level.can_move movement rules."""

    def setUp(self):
        self.level = Level(15, 15)
        self.unit = Unit()
        self.unit.name = "TestUnit"
        self.unit.max_hp = 10
        self.unit.cur_hp = 10
        self.level.add_obj(self.unit, 5, 5)

    def test_given_adjacent_floor_when_checking_can_move_then_true(self):
        self.assertTrue(self.level.can_move(self.unit, 6, 5))

    def test_given_distant_tile_when_checking_can_move_then_false(self):
        self.assertFalse(self.level.can_move(self.unit, 10, 10))

    def test_given_occupied_tile_when_checking_can_move_then_false(self):
        blocker = Unit()
        blocker.name = "Blocker"
        blocker.max_hp = 10
        blocker.cur_hp = 10
        blocker.team = TEAM_ENEMY
        self.level.add_obj(blocker, 6, 5)
        self.assertFalse(self.level.can_move(self.unit, 6, 5))


class TestGetUnitsInBall(unittest.TestCase):
    """Tests for Level.get_units_in_ball."""

    def setUp(self):
        self.level = Level(15, 15)

    def test_given_units_in_range_when_querying_then_returns_them(self):
        u1 = Unit()
        u1.max_hp = 10
        u1.cur_hp = 10
        self.level.add_obj(u1, 5, 5)

        u2 = Unit()
        u2.max_hp = 10
        u2.cur_hp = 10
        self.level.add_obj(u2, 6, 5)

        units = list(self.level.get_units_in_ball(Point(5, 5), 1.5))
        self.assertIn(u1, units)
        self.assertIn(u2, units)

    def test_given_unit_out_of_range_when_querying_then_not_returned(self):
        u1 = Unit()
        u1.max_hp = 10
        u1.cur_hp = 10
        self.level.add_obj(u1, 5, 5)

        u_far = Unit()
        u_far.max_hp = 10
        u_far.cur_hp = 10
        self.level.add_obj(u_far, 12, 12)

        units = list(self.level.get_units_in_ball(Point(5, 5), 2))
        self.assertIn(u1, units)
        self.assertNotIn(u_far, units)


if __name__ == "__main__":
    unittest.main()
