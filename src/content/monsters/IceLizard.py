from Level import *

from CommonContent import *

import random


def IceLizard():

	liz = Unit()
	liz.max_hp = 11
	liz.name = "Ice Lizard"

	liz.spells.append(SimpleRangedAttack(damage=4, range=4, damage_type=Tags.Ice))

	liz.resists[Tags.Ice] = 75
	liz.resists[Tags.Fire] = -50

	liz.tags = [Tags.Living, Tags.Ice]

	return liz
