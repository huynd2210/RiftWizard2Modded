from Level import *

from CommonContent import *

import random


def RotImp():
	unit = Unit()
	unit.max_hp = 12
	unit.name = "Rot Imp"
	unit.asset_name = "imp_rot"
	def onhit(caster, target):
		drain_max_hp(target, 1)

	rot = SimpleRangedAttack(damage=3, range=4, damage_type=Tags.Dark, onhit=onhit)
	rot.description = "Removes 1 max hp from the target"
	rot.name = 'Rot Bolt'

	unit.spells = [rot]
	unit.tags = [Tags.Dark, Tags.Demon]

	unit.resists[Tags.Dark] = 75
	return unit
