from Level import *

from CommonContent import *

import random


def Lich():

	lich = Unit()
	lich.max_hp = 55
	lich.shields = 2
	lich.name = 'Lich'

	lich.spells.append(SimpleRangedAttack(damage=8, range=6, damage_type=Tags.Dark))
	lich.spells.append(LichSealSoulSpell())
	
	lich.resists[Tags.Dark] = 100
	lich.resists[Tags.Arcane] = 50

	lich.tags = [Tags.Dark, Tags.Undead]

	return lich
