from Level import *

from CommonContent import *

import random


def Boggart():
	unit = Unit()
	unit.name = "Boggart"
	unit.max_hp = 6
	unit.shields = 1

	unit.spells.append(SimpleMeleeAttack(4, damage_type=Tags.Arcane))

	unit.tags = [Tags.Living, Tags.Nature, Tags.Arcane]
	
	unit.resists[Tags.Arcane] = 75

	return unit
