from Level import *

from CommonContent import *

import random




def GhostFire():
	unit = Ghost()
	unit.name = "Fire Ghost"
	unit.asset_name = "fire_ghost"
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -100
	fire = SimpleRangedAttack(damage=7, range=5, damage_type=Tags.Fire)
	fire.name = "Fire Bolt"
	unit.spells[0] = fire

	unit.tags.append(Tags.Fire)
	return unit


from .Ghost import Ghost
