from Level import *

from CommonContent import *

import random




def Dryder():
	unit = Unit()
	unit.name = "Dryder"
	unit.asset_name = "aelf_dark_spider"
	unit.max_hp = 38
	unit.shields = 2

	unit.resists[Tags.Dark] = 75

	unit.spells.append(DryderPoisonGaze())
	unit.spells.append(SimpleRangedAttack(damage=5, range=4, damage_type=Tags.Dark))

	unit.tags = [Tags.Living, Tags.Dark, Tags.Poison]

	return unit


from .DryderPoisonGaze import DryderPoisonGaze
