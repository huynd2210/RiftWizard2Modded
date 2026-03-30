from Level import *

from CommonContent import *

import random




def CopperFiend():
	unit = Unit()

	unit.name = "Copper Fiend"
	unit.asset_name = "fiend_copper"

	unit.max_hp = 166

	conductance = SimpleCurse(FiendConductance, 7)
	conductance.cool_down = 3
	conductance.name = "Conductivity"
	conductance.range = 10

	summon_imps = SimpleSummon(CopperImp, num_summons=3, cool_down=7)

	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2

	lightningbolt = SimpleRangedAttack(damage=5, range=11, beam=True, damage_type=Tags.Lightning)

	unit.spells = [summon_imps, conductance, deathgaze, lightningbolt]
	unit.tags = [Tags.Lightning, Tags.Metallic, Tags.Demon]

	unit.resists[Tags.Lightning] = 100

	return unit


from .CopperImp import CopperImp
from .FiendConductance import FiendConductance
