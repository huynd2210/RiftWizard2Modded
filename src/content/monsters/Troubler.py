from Level import *

from CommonContent import *

import random


def Troubler():
	unit = Unit()
	unit.sprite.char = 'T'
	unit.sprite.color = Tags.Arcane.color
	unit.name = "Troubler"

	unit.max_hp = 1
	unit.shields = 1

	unit.resists[Tags.Arcane] = 100

	phasebolt = SimpleRangedAttack(damage=2, range=10, damage_type=Tags.Arcane)
	phasebolt.onhit = lambda caster, target: randomly_teleport(target, 3)
	phasebolt.name = "Phase Bolt"
	phasebolt.description = "Teleports victims randomly up to 3 tiles away"

	unit.spells.append(phasebolt)
	unit.flying=True
	unit.stationary=True

	unit.buffs.append(TeleportyBuff(chance=.1, radius=8))

	unit.tags = [Tags.Arcane]
	unit.asset_name = 'mask'

	return unit
