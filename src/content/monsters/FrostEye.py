from Level import *

from CommonContent import *

import random




def FrostEye():
	unit = FloatingEye()
	unit.name = "Frost Eyeball"
	unit.asset_name = "floating_eyeball_ice"
	unit.spells[0] = SimpleRangedAttack(damage=2, range=99, damage_type=Tags.Ice, buff=FrozenBuff, buff_duration=2)
	unit.tags.append(Tags.Ice)
	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Ice] = 100

	return unit


from .FloatingEye import FloatingEye
