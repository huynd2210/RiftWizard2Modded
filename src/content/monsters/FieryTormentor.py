from Level import *

from CommonContent import *

import random


def FieryTormentor():

	unit = Unit()
	unit.name = "Fiery Tormentor"
	unit.asset_name = "wisp_flame"
	unit.max_hp = 34

	
	burst = SimpleBurst(damage=7, damage_type=Tags.Fire, cool_down=5, radius=4)
	burst.name = "Fiery Torment"

	unit.spells.append(burst)
	lifedrain = SimpleRangedAttack(damage=2, range=2, damage_type=Tags.Dark, drain=True)
	lifedrain.name = "Soul Suck"
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Fire, Tags.Demon]
	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50
	return unit
