from Level import *

from CommonContent import *

import random


def DarkTormentor():

	unit = Unit()
	unit.name = "Dark Tormentor"
	unit.asset_name = "wisp_dark"
	unit.max_hp = 34

	burst = SimpleBurst(damage=7, damage_type=Tags.Dark, cool_down=5, ignore_walls=True, radius=4)
	burst.name = "Dark Torment"

	unit.spells.append(burst)
	lifedrain = SimpleRangedAttack(damage=2, range=2, damage_type=Tags.Dark, drain=True)
	lifedrain.name = "Soul Suck"
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Dark, Tags.Demon]
	unit.resists[Tags.Dark] = 100
	return unit
