from Level import *

from CommonContent import *

import random


def StoneFish():
	unit = Unit()
	unit.max_hp = 75

	unit.name = "Stonefish"
	unit.asset_name = "stonefish"

	unit.tags = [Tags.Living, Tags.Arcane]

	unit.spells.append(SimpleRangedAttack(damage=4, damage_type=Tags.Physical, range=3))

	unit.resists[Tags.Physical] = 75
	unit.resists[Tags.Lightning] = 50
	unit.resists[Tags.Fire] = 50
	unit.resists[Tags.Ice] = -50

	unit.burrowing = True
	return unit
