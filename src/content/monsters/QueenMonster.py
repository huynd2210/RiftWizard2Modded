from Level import *

from CommonContent import *

import random




def QueenMonster(base_spawner):
	unit = base_spawner()
	unit.name = "%s Queen" % unit.name
	unit.asset_name += '_mother'

	unit.max_hp = 96
	if unit.shields:
		unit.shields += 2

	def babyspider():
		unit = base_spawner()
		unit.name = "Baby %s" % unit.name
		unit.asset_name += '_child'
		unit.max_hp = 3
		for s in unit.spells:
			if hasattr(s, 'damage'):
				s.damage = 1

		unit.is_coward = True
		unit.buffs = [b for b in unit.buffs if not isinstance(b, SpiderBuff)]
		unit.buffs.append(MatureInto(base_spawner, 8))

		return unit

	unit.spells.insert(0, SimpleSummon(babyspider, num_summons=4, cool_down=12))
	return unit


from .SpiderBuff import SpiderBuff
