from Level import *

from CommonContent import *

import random




def RedMushboom():
	unit = Unit()
	unit.name = "Red Mushboom"

	unit.asset_name = "mushboom_red"

	unit.max_hp = 11

	spores = SimpleRangedAttack(damage=5, damage_type=Tags.Fire, range=2)
	spores.cool_down = 3
	spores.name = "Fire Spores"
	unit.spells.append(spores)

	unit.buffs.append(RedMushboomBuff())

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Poison] = 100
	unit.tags = [Tags.Nature, Tags.Fire]
	return unit


from .RedMushboomBuff import RedMushboomBuff
