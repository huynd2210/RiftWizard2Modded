from Level import *

from CommonContent import *

import random


def IcyTormentor():

	unit = Unit()
	unit.name = "Frosty Tormentor"
	unit.asset_name = "wisp_frost"
	unit.max_hp = 34

	def freeze(caster, target):
		target.apply_buff(FrozenBuff(), 1)

	burst = SimpleBurst(damage=7, damage_type=Tags.Ice, cool_down=5, radius=4, onhit=freeze)
	burst.description = "Applies frozen for 1 turn"
	burst.name = "Frosty Torment"

	unit.spells.append(burst)
	lifedrain = SimpleRangedAttack(damage=2, range=2, damage_type=Tags.Dark, drain=True)
	lifedrain.name = "Soul Suck"
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Ice, Tags.Demon]
	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Fire] = -50
	return unit
