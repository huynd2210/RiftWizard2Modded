from Level import *

from CommonContent import *

import random


def StarLion():

	unit = Unit()
	unit.max_hp = 20

	unit.name = "Star Lion"
	unit.asset_name = "starfire_lion"

	unit.resists[Tags.Arcane] = 100

	void = SimpleRangedAttack(damage=5, beam=True, range=5, melt=True, damage_type=Tags.Arcane, cool_down=2)
	void.name = "Void"
	melee = SimpleMeleeAttack(6)
	melee.name = "Claw"
	unit.spells = [void, melee]

	unit.tags = [Tags.Arcane, Tags.Living]

	return unit
