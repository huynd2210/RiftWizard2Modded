from Level import *

from CommonContent import *

import random




def GhostMass():
	unit = Ghost()
	unit.max_hp = 28
	unit.name = "Ghostly Mass"
	unit.asset_name = "ghostly_mass"
	unit.spells[0].damage *= 2
	unit.buffs.append(SpawnOnDeath(Ghost, 8))
	return unit


from .Ghost import Ghost
