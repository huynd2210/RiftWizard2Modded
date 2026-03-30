from Level import *

from CommonContent import *

import random




def Warlock():
	unit = Unit()
	unit.name = "Warlock"
	unit.tags = [Tags.Living, Tags.Chaos]
	unit.asset_name = "imp_collector"
	unit.max_hp = 66
	unit.shields = 1

	imp_summon = SimpleSummon(RandomImp, num_summons=6, cool_down=10, duration=5)
	imp_summon.name = "Imp Gate"

	swap = WizardSwap(Tags.Demon)
	swap.name = "Fiend Swap"
	swap.cool_down = 7

	unit.spells = [imp_summon, swap, WarlockChaosBarrage()]

	return unit


from .RandomImp import RandomImp
from .WarlockChaosBarrage import WarlockChaosBarrage
from .WizardSwap import WizardSwap
