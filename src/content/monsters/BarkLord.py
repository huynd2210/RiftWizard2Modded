from Level import *

from CommonContent import *

import random




def BarkLord():
	unit = Unit()
	unit.tags = [Tags.Nature, Tags.Living]
	unit.name = "Bark Lord"
	unit.asset_name = "bark_lord"


	swap = WizardSwap(Tags.Nature)
	
	swap.name = "Life Swap"
	swap.cool_down = 10

	unit.spells.append(SimpleSummon(ThornPlant, num_summons=3, sort_dist=False, cool_down=15, radius=5))
	unit.spells.append(swap)
	unit.spells.append(SimpleMeleeAttack(22))

	unit.max_hp = 95

	unit.resists[Tags.Fire] = -100
	unit.resists[Tags.Physical] = 50

	unit.buffs.append(RegenBuff(1))

	return unit


from .ThornPlant import ThornPlant
from .WizardSwap import WizardSwap
