from Level import *

from CommonContent import *

import random


def BloodBear():

	unit = Unit()
	unit.name = "Blood Bear"
	unit.tags = [Tags.Nature, Tags.Demon]
	unit.resists[Tags.Dark] = 75
	unit.max_hp = 75

	melee = SimpleMeleeAttack(10)
	melee.onhit = bloodrage(4)
	melee.name = "Frenzy Claw"
	melee.description = "Gain +4 damage for 10 turns with each attack"

	unit.spells.append(melee)
	return unit
