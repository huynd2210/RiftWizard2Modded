from Level import *

from CommonContent import *

import random


def IronImp():
	unit = Unit()
	unit.sprite.char = 'i'
	unit.sprite.color = Color(140, 140, 145)
	unit.name = "Iron Imp"
	unit.description = "Fires projectiles"
	unit.max_hp = 5
	unit.resists[Tags.Dark] = 75
	unit.spells.append(SimpleRangedAttack(name="Imp Shot", damage=3, range=3, damage_type=Tags.Physical))
	unit.tags = [Tags.Demon, Tags.Metallic]
	unit.flying = True
	return unit
