from Level import *

from CommonContent import *

import random


def Yeti():

	unit = Unit()

	unit.name = "Yeti"
	unit.max_hp = 75

	unit.spells.append(SimpleMeleeAttack(14))
	unit.buffs.append(DamageAuraBuff(damage=1, damage_type=Tags.Ice, radius=4, friendly_fire=False))


	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Fire] = -50

	unit.tags = [Tags.Ice, Tags.Living]

	return unit
