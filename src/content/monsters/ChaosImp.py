from Level import *

from CommonContent import *

import random




def ChaosImp():
	unit = FireImp()
	unit.max_hp = 12
	unit.name = "Chaos Imp"
	unit.asset_name = "imp_chaos"
	unit.resists[Tags.Lightning] = 75

	shards = SimpleRangedAttack(damage=6, range=3, damage_type=[Tags.Lightning, Tags.Fire], radius=1)
	shards.name = "Chaos Shards"
	unit.spells = [shards]

	unit.tags.append(Tags.Lightning)
	return unit


from .FireImp import FireImp
