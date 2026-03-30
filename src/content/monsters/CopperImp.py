from Level import *

from CommonContent import *

import random




def CopperImp():
	unit = IronImp()
	unit.max_hp = 12
	unit.name = "Copper Imp"
	unit.asset_name = "imp_copper"
	lbolt = SimpleRangedAttack(damage=4, range=5, beam=True, damage_type=Tags.Lightning)
	lbolt.name = "Lightning Bolt"
	lbolt.cool_down = 2
	coppershard = SimpleRangedAttack(damage=7, range=3, damage_type=Tags.Physical)
	coppershard.cool_down = 2
	unit.spells = [lbolt, coppershard]
	unit.tags.append(Tags.Lightning)
	return unit


from .IronImp import IronImp
