from Level import *

from CommonContent import *

import random


def IceLion():

	unit = Unit()
	unit.max_hp = 20

	unit.name = "Ice Lion"
	unit.asset_name = "deathchill_lion"

	unit.resists[Tags.Ice] = 100

	ice = SimpleRangedAttack(damage=5, beam=True, range=5, damage_type=Tags.Ice, cool_down=2)
	ice.name = "Ice"
	melee = SimpleMeleeAttack(6)
	melee.name = "Claw"
	unit.spells = [ice, melee]

	unit.tags = [Tags.Ice, Tags.Living]

	return unit
