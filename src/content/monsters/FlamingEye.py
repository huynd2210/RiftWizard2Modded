from Level import *

from CommonContent import *

import random




def FlamingEye():
	unit = FloatingEye()
	unit.name = "Flaming Eyeball"
	unit.spells = [SimpleRangedAttack(damage=4, range=99, radius=1, damage_type=Tags.Fire)]
	unit.tags.append(Tags.Fire)
	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Fire] = 100

	return unit


from .FloatingEye import FloatingEye
