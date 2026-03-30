from Level import *

from CommonContent import *

import random




def FurnaceImp():
	unit = FireImp()
	unit.max_hp = 12
	unit.name = "Furnace Imp"
	unit.asset_name = "imp_furnace"
	unit.resists[Tags.Physical] = 75

	shards = SimpleRangedAttack(damage=4, range=3, damage_type=[Tags.Physical, Tags.Fire], radius=1)
	shards.name = "Furnace Shards"
	unit.spells = [shards]

	unit.buffs.append(DamageAuraBuff(damage=1, damage_type=Tags.Fire, radius=4))
	unit.resists[Tags.Ice] = -50
	unit.tags.append(Tags.Metallic)
	return unit


from .FireImp import FireImp
