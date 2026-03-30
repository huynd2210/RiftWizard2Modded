from Level import *

from CommonContent import *

import random


def Bloodhound():

	unit = Unit()

	unit.name = "Blood Hound"
	unit.asset_name = "blood_wolf"
	unit.max_hp = 19

	melee = SimpleMeleeAttack(6)
	melee.onhit = bloodrage(2)
	melee.name = "Frenzy Bite"
	melee.description = "Gain +2 damage for 10 turns with each attack"
	unit.spells.append(melee)

	unit.spells.append(LeapAttack(damage=6, damage_type=Tags.Physical, range=3))
	unit.tags = [Tags.Demon, Tags.Nature]
	unit.resists[Tags.Dark] = 75

	return unit
