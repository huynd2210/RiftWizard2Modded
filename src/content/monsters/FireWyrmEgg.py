from Level import *

from CommonContent import *

import random




def FireWyrmEgg():
	unit = Unit()
	unit.name = "Fire Wyrm Egg"
	unit.asset_name = "red_wyrm_egg"

	unit.max_hp = 14

	unit.stationary = True
	unit.buffs.append(RespawnAs(FireWyrm))

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Physical] = 50
	unit.tags = [Tags.Living, Tags.Fire]
	return unit


from .FireWyrm import FireWyrm
