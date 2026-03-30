from Level import *

from CommonContent import *

import random


def FireImp():
	unit = Unit()
	unit.sprite.char = 'i'
	unit.sprite.color = Color(200, 60, 70)
	unit.name = "Fire Imp"
	unit.description = "Fires projectiles"
	unit.max_hp = 5
	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Ice] = -75
	unit.resists[Tags.Dark] = 75
	unit.spells.append(SimpleRangedAttack(name="Imp Fire", damage=3, range=3, damage_type=Tags.Fire))
	unit.tags = [Tags.Demon, Tags.Fire]
	unit.flying = True
	return unit
