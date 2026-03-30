from Level import *

from CommonContent import *

import random




def IceSlime():

	unit = Unit()

	unit.name = "Ice Slime"
	unit.max_hp = 10

	unit.tags = [Tags.Slime, Tags.Ice]

	unit.spells.append(SimpleRangedAttack(damage=3, damage_type=Tags.Ice, range=3))

	unit.buffs.append(SlimeBuff(spawner=IceSlime))

	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100

	return unit


from .SlimeBuff import SlimeBuff
