from Level import *

from CommonContent import *

import random




def AshImp():
	unit = FireImp()
	unit.max_hp = 16
	unit.name = "Ash Imp"
	unit.asset_name = "imp_ash"

	shards = SimpleRangedAttack(damage=6, range=3, damage_type=Tags.Fire, buff=BlindBuff, buff_duration=1)
	shards.name = "Ash Bolt"
	unit.spells = [shards]
	return unit


from .FireImp import FireImp
