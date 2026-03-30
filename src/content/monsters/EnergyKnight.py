from Level import *

from CommonContent import *

import random


def EnergyKnight():
	unit = Unit()
	unit.name = "Energy Knight"

	unit.max_hp = 185
	unit.shields = 6

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Lightning] = 100

	melee = SimpleMeleeAttack(damage=6, damage_type=Tags.Physical, onhit=lambda caster, target: randomly_teleport(target, 5))
	unit.spells.append(melee)
	melee.description = "Teleports the target to a random location up to 5 tiles away"

	leap = LeapAttack(damage=10, range=7, damage_type=Tags.Lightning)
	leap.name = "Flash of Lightning"
	leap.cool_down = 7
	unit.spells.append(leap)


	unit.tags = [Tags.Lightning, Tags.Arcane, Tags.Living]
	return unit
