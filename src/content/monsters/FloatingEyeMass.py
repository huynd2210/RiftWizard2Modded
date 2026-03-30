from Level import *

from CommonContent import *

import random




def FloatingEyeMass():
	unit = FloatingEye()
	unit.name = "Mass of Eyes"
	unit.asset_name = "floating_eyeball_mass"
	unit.max_hp += 17
	unit.shields += 1
	unit.spells[0].radius = 2
	unit.spells[0].damage = 4
	unit.buffs.append(SpawnOnDeath(FloatingEye, 6))
	return unit


from .FloatingEye import FloatingEye
