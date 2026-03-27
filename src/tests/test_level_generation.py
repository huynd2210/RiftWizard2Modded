import sys
import os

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

def test_given_difficulty_when_generating_level_then_no_errors():
    # Given
    for i in range(50):
        # When
        print("Generating level %d" % i)
        difficulty = (i % 25) + 1
        level = LevelGenerator(difficulty=i).make_level()
        
        # Then (implicitly, no exception should be raised)
        assert(level is not None)

def test_given_seed_when_generating_level_then_generation_is_deterministic():
    # Given
    for diff, seed in [(10, .5234), (1, 3), (1, 5), (20, .123123), (25, .135599)]:
        # When
        generator1 = LevelGenerator(difficulty=diff, seed=seed)
        l1 = generator1.make_level()

        generator2 = LevelGenerator(difficulty=diff, seed=seed)
        l2 = generator2.make_level()
        print("Comparing levelgen for difficutly %d seed %f" % (diff, seed))

        # Then
        for i in range(LEVEL_SIZE-1):
            for j in range(LEVEL_SIZE-1):
                t1 = l1.tiles[i][j]
                t2 = l2.tiles[i][j]

                if t1.can_walk != t2.can_walk or t1.can_see != t2.can_see:
                    print("Tile discrepency at %d, %d" % (i, j))
                    print("Tile1: Walkable %d, Visible %d" % (t1.can_walk, t1.can_see))
                    print("Tile2: Walkable %d, Visible %d" % (t2.can_walk, t2.can_see))
                    assert(False)
                
                if t1.prop:
                    if not t2.prop:
                        print("Map 1 has a %s at %d, %d, Map 2 has nothing" % (t1.prop.name, i, j))
                        assert(t2.prop)
                    if not (t1.prop.name == t2.prop.name):
                        print("Map 1 has a %s at %d, %d, Map 2 has %s" % (t1.prop.name, i, j, t2.prop.name))
                        assert(t1.prop.name == t2.prop.name)

                if t1.unit:
                    if not t2.unit:
                        print("Map 1 has a %s at %d, %d, Map 2 has nothing" % (t1.unit.name, i, j))
                        assert(t2.unit)
                    if not (t1.unit.name == t2.unit.name):
                        print("Map 1 has a %s at %d, %d, Map 2 has %s" % (t1.unit.name, i, j, t2.unit.name))
                        assert(t1.unit.name == t2.unit.name)

if __name__ == "__main__":
    test_given_difficulty_when_generating_level_then_no_errors()
    test_given_seed_when_generating_level_then_generation_is_deterministic()
    print("All level generation tests passed!")
