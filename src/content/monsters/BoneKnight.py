from Level import *

from CommonContent import *

import random


def BoneKnight():

	unit = Unit()

	unit.name = "Bone Knight"

	unit.max_hp = 40
	unit.shields = 1

	unit.tags = [Tags.Undead]

	melee = SimpleMeleeAttack(damage=9, damage_type=Tags.Dark)
	melee.name = "Wight Blade"

	def drain(caster, target):
		if Tags.Living in target.tags:
			drain_max_hp(target, 2)

	melee.onhit = drain
	melee.description = "Living targets lose 2 max hp"
	unit.spells.append(melee)

	return unit
