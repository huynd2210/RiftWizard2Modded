from Level import *

from CommonContent import *

import random


def Efreet():

	unit = Unit()

	unit.sprite.char = 'E'
	unit.sprite.color = Color(255, 0, 0)
	unit.max_hp = 45
	unit.name = "Efreet"

	unit.buffs.append(DamageAuraBuff(damage_type=Tags.Fire, damage=2, radius=5, friendly_fire=False))
	unit.spells.append(SimpleRangedAttack(damage=5, range=3, damage_type=Tags.Fire))

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50
	unit.flying = True

	unit.tags = [Tags.Fire]

	unit.buffs.append(TeleportyBuff())

	return unit
