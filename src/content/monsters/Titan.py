from Level import *

from CommonContent import *

import random


def Titan():
	unit = Unit()
	unit.name = "Titan"

	unit.max_hp = 244

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Holy] = 75
	unit.resists[Tags.Dark] = 75

	fire = SimpleRangedAttack(damage=19, damage_type=Tags.Fire, range=7, radius=3, cool_down=4)
	melee = SimpleMeleeAttack(damage=35)

	unit.spells = [melee, fire]

	unit.tags = [Tags.Fire, Tags.Living, Tags.Holy]
	return unit
