import sys
import os
# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from LevelGen import *

for i in range(1, 6):
	print(i)
	ops = get_spawn_options(difficulty=i+1, num_spawns=999)
	for op in ops:
		print(op[0]().name)
	print(' ')

for i in range(1, 25):
	print(get_spawn_min_max(i))