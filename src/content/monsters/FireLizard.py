from Level import *

from CommonContent import *

import random


def FireLizard():

	liz = Unit()
	liz.max_hp = 11
	liz.name = "Fire Lizard"

	liz.spells.append(SimpleRangedAttack(damage=4, range=4, damage_type=Tags.Fire))

	liz.resists[Tags.Fire] = 75
	liz.resists[Tags.Ice] = -50

	liz.tags = [Tags.Living, Tags.Fire]

	return liz
