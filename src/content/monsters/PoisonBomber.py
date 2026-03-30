from Level import *

from CommonContent import *

import random




def PoisonBomber():
	unit = Unit()
	unit.name = "Poison Bomber"
	unit.asset_name = "poison_bomber"
	unit.description = "Explodes on death, dealing poison damage."
	unit.max_hp = 1
	unit.buffs.append(PoisonBomberBuff())
	unit.spells.append(PoisonBomberSuicide())
	unit.tags = [Tags.Poison]
	return unit


from .PoisonBomberBuff import PoisonBomberBuff
from .PoisonBomberSuicide import PoisonBomberSuicide
