from Level import *

from CommonContent import *

import random


def FrostfireTormentor():

	unit = Unit()
	unit.name = "Frostfire Tormentor"
	unit.asset_name = "tormentor_frostfire"
	unit.max_hp = 56

	burst = SimpleBurst(damage=7, damage_type=Tags.Fire, cool_down=5, radius=4)
	burst.name = "Fiery Torment"

	unit.spells.append(burst)

	def freeze(caster, target):
		target.apply_buff(FrozenBuff(), 1)

	burst = SimpleBurst(damage=7, damage_type=Tags.Ice, cool_down=5, radius=4, onhit=freeze, extra_desc="Applies 2 turns of freeze")
	burst.name = "Frosty Torment"

	unit.spells.append(burst)

	lifedrain = SimpleRangedAttack(damage=2, range=2, damage_type=Tags.Dark, drain=True)
	lifedrain.name = "Soul Suck"
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Fire, Tags.Ice, Tags.Demon]
	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = 100
	return unit
