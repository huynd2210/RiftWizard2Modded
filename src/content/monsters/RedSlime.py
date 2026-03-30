from Level import *

from CommonContent import *

import random




def RedSlime():

	unit = Unit()

	unit.name = "Red Slime"
	unit.max_hp = 10

	unit.tags = [Tags.Slime, Tags.Fire]

	unit.spells.append(SimpleRangedAttack(damage=3, damage_type=Tags.Fire, range=3))

	unit.buffs.append(SlimeBuff(spawner=RedSlime))

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -100
	unit.resists[Tags.Physical] = 50

	return unit


from .SlimeBuff import SlimeBuff
