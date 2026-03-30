from Level import *

from CommonContent import *

import random


def SparkImp():
	unit = Unit()
	unit.sprite.char = 'i'
	unit.sprite.color = Color(190, 190, 250)
	unit.name = "Spark Imp"
	unit.description = "Fires projectiles"
	unit.max_hp = 5
	unit.resists[Tags.Lightning] = 75
	unit.resists[Tags.Dark] = 75
	unit.spells.append(SimpleRangedAttack(name="Imp Spark", damage=3, range=3, damage_type=Tags.Lightning))
	unit.tags = [Tags.Demon, Tags.Lightning]
	unit.flying = True
	return unit
