from Level import *

from CommonContent import *

import random




def TwoHeadedSnake():
	unit = Snake()
	unit.name = "Two Headed Snake"
	unit.asset_name = 'two_headed_snake'
	unit.max_hp *= 2
	unit.buffs.append(SpawnOnDeath(Snake, 2))
	return unit


from .Snake import Snake
