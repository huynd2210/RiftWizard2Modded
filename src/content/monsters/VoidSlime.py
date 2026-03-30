from Level import *

from CommonContent import *

import random




def VoidSlime():

	unit = Unit()

	unit.name = "Void Slime"
	unit.max_hp = 10

	unit.tags = [Tags.Slime, Tags.Arcane]

	unit.spells.append(SimpleRangedAttack(damage=3, damage_type=Tags.Arcane, range=5, melt=True, beam=True))

	unit.buffs.append(SlimeBuff(spawner=VoidSlime))
	unit.buffs.append(TeleportyBuff(radius=7))

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Physical] = 50

	return unit


from .SlimeBuff import SlimeBuff
