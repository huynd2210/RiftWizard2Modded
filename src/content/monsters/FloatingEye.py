from Level import *

from CommonContent import *

import random


def FloatingEye():
	unit = Unit()
	unit.name = "Floating Eyeball"
	unit.sprite.char = 'e'
	unit.sprite.color = Tags.Arcane.color
	unit.max_hp = 1
	unit.shields = 4
	unit.resists[Tags.Arcane] = 100
	unit.flying = True
	unit.spells.append(SimpleRangedAttack(damage=2, range=99, damage_type=Tags.Arcane))
	unit.buffs.append(TeleportyBuff())

	unit.tags = [Tags.Arcane, Tags.Demon]
	return unit
