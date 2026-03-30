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

from Game import *
from Level import *
from LevelGen import LevelGenerator
from Prop import Portal


class TestLevelGenerationBasic(unittest.TestCase):
    """Test that levels generate without errors across various difficulties."""

    def test_given_low_difficulty_when_generating_then_no_errors(self):
        for difficulty in range(1, 6):
            with self.subTest(difficulty=difficulty):
                level = LevelGenerator(difficulty=difficulty).make_level()
                self.assertIsNotNone(level)

    def test_given_mid_difficulty_when_generating_then_no_errors(self):
        for difficulty in range(10, 16):
            with self.subTest(difficulty=difficulty):
                level = LevelGenerator(difficulty=difficulty).make_level()
                self.assertIsNotNone(level)

    def test_given_high_difficulty_when_generating_then_no_errors(self):
        for difficulty in range(20, 26):
            with self.subTest(difficulty=difficulty):
                level = LevelGenerator(difficulty=difficulty).make_level()
                self.assertIsNotNone(level)


class TestLevelGenerationDeterminism(unittest.TestCase):
    """Test that identical seeds produce identical levels."""

    def test_given_same_seed_when_generating_twice_then_maps_match(self):
        test_cases = [(10, 0.5234), (1, 3), (20, 0.123123), (25, 0.135599)]
        for diff, seed in test_cases:
            with self.subTest(difficulty=diff, seed=seed):
                l1 = LevelGenerator(difficulty=diff, seed=seed).make_level()
                l2 = LevelGenerator(difficulty=diff, seed=seed).make_level()

                for i in range(LEVEL_SIZE - 1):
                    for j in range(LEVEL_SIZE - 1):
                        t1 = l1.tiles[i][j]
                        t2 = l2.tiles[i][j]
                        self.assertEqual(t1.can_walk, t2.can_walk,
                            msg="Tile walkability mismatch at (%d, %d)" % (i, j))
                        self.assertEqual(t1.can_see, t2.can_see,
                            msg="Tile visibility mismatch at (%d, %d)" % (i, j))

    def test_given_same_seed_when_generating_then_units_match(self):
        diff, seed = 10, 0.5234
        l1 = LevelGenerator(difficulty=diff, seed=seed).make_level()
        l2 = LevelGenerator(difficulty=diff, seed=seed).make_level()

        for i in range(LEVEL_SIZE - 1):
            for j in range(LEVEL_SIZE - 1):
                t1 = l1.tiles[i][j]
                t2 = l2.tiles[i][j]
                if t1.unit:
                    self.assertIsNotNone(t2.unit,
                        msg="Map 1 has %s at (%d,%d), Map 2 has nothing" % (t1.unit.name, i, j))
                    self.assertEqual(t1.unit.name, t2.unit.name,
                        msg="Unit mismatch at (%d,%d): %s vs %s" % (i, j, t1.unit.name, t2.unit.name))


class TestLevelGenerationContent(unittest.TestCase):
    """Test that generated levels contain expected structural content."""

    def test_given_generated_level_when_checking_then_has_walkable_tiles(self):
        level = LevelGenerator(difficulty=5).make_level()
        walkable = [t for t in level.iter_tiles() if t.can_walk]
        self.assertGreater(len(walkable), 0, "Level should have walkable tiles")

    def test_given_generated_level_when_checking_then_has_portals(self):
        level = LevelGenerator(difficulty=5).make_level()
        portals = [p for p in level.props if isinstance(p, Portal)]
        self.assertGreater(len(portals), 0, "Level should have at least one portal")

    def test_given_generated_level_when_checking_then_has_enemy_units(self):
        level = LevelGenerator(difficulty=10).make_level()
        enemies = [u for u in level.units if u.team == TEAM_ENEMY]
        self.assertGreater(len(enemies), 0, "Level should have enemy units")

    def test_given_generated_level_when_checking_then_dimensions_are_correct(self):
        level = LevelGenerator(difficulty=5).make_level()
        self.assertEqual(level.width, LEVEL_SIZE)
        self.assertEqual(level.height, LEVEL_SIZE)


if __name__ == "__main__":
    unittest.main()
