from Level import *

from CommonContent import *

import random


def FireBelcher():
	liz = Unit()
	liz.max_hp = 23
	liz.name = "Fire Belcher"
	liz.asset_name = "fire_lizard_giant"

	liz.resists[Tags.Fire] = 75
	liz.resists[Tags.Ice] = -50

	liz.tags = [Tags.Living, Tags.Fire]

	liz.spells.append(SimpleRangedAttack(damage=4, range=5, radius=2, damage_type=Tags.Fire))

	return liz
