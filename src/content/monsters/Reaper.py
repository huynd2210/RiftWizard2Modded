from Level import *

from CommonContent import *

import random


def Reaper():
	unit = Unit()
	unit.name = "Reaper"
	unit.max_hp = 31
	unit.shields = 2
	unit.resists[Tags.Physical] = 100
	unit.resists[Tags.Dark] = 100


	touch = SimpleMeleeAttack(damage=200, damage_type=Tags.Dark)
	touch.name = "Death Touch"
	unit.flying = True
	unit.buffs.append(TeleportyBuff())

	unit.spells = [touch]

	unit.tags = [Tags.Undead, Tags.Dark]

	return unit
