from Level import *

from CommonContent import *

import random




def IceWyrmEgg():
	unit = Unit()
	unit.name = "Ice Wyrm Egg"
	unit.asset_name = "blue_wyrm_egg"

	unit.max_hp = 14

	unit.stationary = True
	unit.buffs.append(RespawnAs(IceWyrm))

	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Physical] = 50
	unit.tags = [Tags.Living, Tags.Ice]
	return unit


from .IceWyrm import IceWyrm
