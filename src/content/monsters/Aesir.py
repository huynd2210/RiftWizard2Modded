from Level import *

from CommonContent import *

import random


def Aesir():
	unit = Unit()
	unit.name = "Aesir"
	unit.max_hp = 121
	unit.shields = 3

	unit.resists[Tags.Lightning] = 100
	unit.resists[Tags.Holy] = 75
	unit.resists[Tags.Dark] = 75

	lightning = SimpleRangedAttack(damage=22, damage_type=Tags.Lightning, range=12, beam=True, cool_down=4)
	melee = SimpleMeleeAttack(29)

	unit.spells = [melee, lightning]

	unit.tags = [Tags.Lightning, Tags.Living, Tags.Holy]
	return unit
