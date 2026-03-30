from Level import *

from CommonContent import *

import random


def RedLion():

	unit = Unit()
	unit.max_hp = 20

	unit.name = "Fire Lion"
	unit.asset_name = "chaos_lion"

	unit.resists[Tags.Fire] = 100

	fire = SimpleRangedAttack(damage=5, range=5, damage_type=Tags.Fire, cool_down=2)
	fire.name = "Fire"
	melee = SimpleMeleeAttack(6)
	unit.spells = [fire, melee]

	unit.tags = [Tags.Fire, Tags.Living]

	return unit
