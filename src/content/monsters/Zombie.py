from Level import *

from CommonContent import *

import random


def Zombie():
	unit = Unit()
	unit.tags = [Tags.Undead]
	unit.name = "Rotting Zombie"
	unit.asset_name = "zombie"
	unit.max_hp = 29

	def onhit(caster, target):
		drain_max_hp(target, 1)

	melee = SimpleMeleeAttack(damage=5, onhit=onhit)
	melee.description = "Removes 1 max hp from the target"

	unit.spells.append(melee)

	# Todo- on death, split into zombie hand zombie head (14 hp and 7 hp) with same rot ability?

	return unit
