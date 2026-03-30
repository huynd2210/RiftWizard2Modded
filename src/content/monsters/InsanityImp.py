from Level import *

from CommonContent import *

import random


def InsanityImp():
	unit = Unit()
	unit.flying = True
	unit.tags = [Tags.Demon, Tags.Arcane]
	unit.max_hp = 12
	unit.name = "Insanity Imp"
	unit.asset_name = "imp_insanity"

	unit.resists[Tags.Arcane] = 75
	unit.resists[Tags.Dark] = 75

	def onhit(caster, target):
		randomly_teleport(target, 4)

	insanity = SimpleRangedAttack(damage=3, range=6, damage_type=Tags.Arcane, onhit=onhit)
	insanity.description = "Teleports target unit up to 4 tiles away"
	insanity.name = "Phase Bolt"
	unit.spells = [insanity]

	return unit
