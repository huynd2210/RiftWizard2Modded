from Level import *

from CommonContent import *

import random


def StarSwimmer():
	unit = Unit()
	unit.max_hp = 30
	unit.shields = 2

	unit.name = "Star Swimmer"
	unit.tags = [Tags.Arcane]

	unit.resists[Tags.Arcane] = 100

	phasebolt = SimpleRangedAttack(damage=3, range=11, damage_type=Tags.Arcane, radius=2)
	phasebolt.onhit = lambda caster, target: randomly_teleport(target, 4)
	phasebolt.name = "Phase Blast"
	phasebolt.description = "Teleports victims randomly up to 4 tiles away"

	unit.spells.append(phasebolt)
	unit.flying=True
	unit.stationary=True

	unit.buffs.append(TeleportyBuff(chance=.1, radius=10))

	return unit
