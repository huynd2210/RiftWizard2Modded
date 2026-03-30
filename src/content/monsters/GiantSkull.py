from Level import *

from CommonContent import *

import random


def GiantSkull():
	unit = Unit()
	unit.flying = True
	
	unit.max_hp = 78

	unit.name = "Giant Floating Skull"
	unit.asset_name = "giant_skull"
	unit.stationary = True

	deathgaze = SimpleRangedAttack(damage=13, damage_type=Tags.Dark, range=14, beam=True)
	deathgaze.name = "Death Gaze"
	deathgaze.cool_down = 2

	unit.spells.append(deathgaze)

	unit.buffs.append(TeleportyBuff(chance=.1, radius=8))
	unit.resists[Tags.Dark] = 100
	unit.tags = [Tags.Undead, Tags.Dark]
	return unit
