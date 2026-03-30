from Level import *

from CommonContent import *

import random


def IceBelcher():
	liz = Unit()
	liz.max_hp = 23
	liz.name = "Ice Belcher"
	liz.asset_name = "ice_lizard_giant"

	liz.resists[Tags.Ice] = 75
	liz.resists[Tags.Fire] = -50

	liz.tags = [Tags.Living, Tags.Ice]

	liz.spells.append(SimpleRangedAttack(damage=4, range=5, radius=2, damage_type=Tags.Ice, buff=FrozenBuff, buff_duration=1))

	return liz
