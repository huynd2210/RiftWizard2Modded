from Level import *

from CommonContent import *

import random


def DancingBlade():
	unit = Unit()
	unit.name = "Dancing Blade"
	unit.asset_name = "spectral_blade"
	unit.max_hp = 9
	unit.shields = 2

	unit.spells.append(LeapAttack(damage=9, range=4))

	unit.flying = True

	unit.tags = [Tags.Construct, Tags.Metallic, Tags.Arcane]

	unit.resists[Tags.Arcane] = 100

	return unit
