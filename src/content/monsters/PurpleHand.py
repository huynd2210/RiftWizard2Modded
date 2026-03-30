from Level import *

from CommonContent import *

import random


def PurpleHand():

	unit = Unit()
	unit.name = "Purple Hand"
	unit.asset_name = "giant_hand"

	unit.shields = 1
	unit.max_hp = 38

	melee = SimpleMeleeAttack(13, damage_type=Tags.Arcane)
	melee.onhit = lambda caster, target: randomly_teleport(target, 5)
	melee.name = "Void Flick"
	melee.description = "Randomly teleport the target up to 5 tiles away."

	unit.spells.append(melee)

	unit.tags = [Tags.Arcane]

	unit.resists[Tags.Arcane] = 75
	return unit
