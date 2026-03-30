from Level import *

from CommonContent import *

import random




def RedCyclops():
	unit = Unit()
	unit.sprite.char = 'C'
	unit.sprite.color = Color(180, 180, 185)
	unit.name = "Red Cyclops"
	unit.max_hp = 126
	unit.spells.append(CyclopsEnemyBat())
	unit.spells.append(CyclopsAllyBat())
	unit.tags = [Tags.Living]
	return unit


from .Cyclops import Cyclops
from .CyclopsAllyBat import CyclopsAllyBat
from .CyclopsEnemyBat import CyclopsEnemyBat
