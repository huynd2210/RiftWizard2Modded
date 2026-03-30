from Level import *

from CommonContent import *

import random


def Thunderbird():
	unit = Unit()
	unit.name = "Thunderbird"
	unit.max_hp = 22
	unit.shields = 1

	unit.flying = True

	claw = SimpleMeleeAttack(damage=5, damage_type=Tags.Lightning)
	claw.name = "Lightning Talons"

	dive = LeapAttack(damage=5, damage_type=Tags.Lightning, range=5, is_leap=True)
	dive.name = "Lightning Dive"
	dive.cool_down = 3

	unit.spells.append(dive)
	unit.spells.append(claw)

	unit.resists[Tags.Lightning] = 75
	unit.tags = [Tags.Lightning, Tags.Nature, Tags.Living]

	return unit
