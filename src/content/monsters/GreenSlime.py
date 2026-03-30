from Level import *

from CommonContent import *

import random




def GreenSlime():

	unit = Unit()
	unit.name = "Green Slime"

	unit.max_hp = 10

	unit.tags = [Tags.Slime]

	unit.spells.append(SimpleMeleeAttack(3, damage_type=Tags.Poison))
	unit.buffs.append(SlimeBuff(spawner=GreenSlime))

	unit.resists[Tags.Poison] = 100
	unit.resists[Tags.Physical] = 50

	return unit


from .SlimeBuff import SlimeBuff
