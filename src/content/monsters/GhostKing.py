from Level import *

from CommonContent import *

import random




def GhostKing():
	unit = Ghost()
	unit.name = "Ghost King"
	unit.max_hp = 45
	unit.spells.insert(0, KingSpell(Ghost))
	return unit


from .Ghost import Ghost
