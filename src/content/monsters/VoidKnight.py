from Level import *

from CommonContent import *

import random


def VoidKnight():

	unit = Unit()

	unit.name = "Void Knight"

	unit.max_hp = 170
	unit.shields = 2

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Dark] = 50

	unit.sprite.char = 'K'
	unit.sprite.color = Color(100, 255, 255)

	melee = SimpleMeleeAttack(damage=6, damage_type=Tags.Physical, onhit=lambda caster, target: randomly_teleport(target, 5))
	unit.spells.append(melee)
	melee.get_description = lambda : "Teleports the target to a random location up to 5 tiles away"

	charge = LeapAttack(damage=10, damage_type=Tags.Arcane, range=6, is_ghost=True)
	charge.name = "Aether Charge"
	charge.get_description = lambda : "Ignores obstacles"
	unit.spells.append(charge)
	
	unit.tags = [Tags.Arcane, Tags.Living]
	return unit
