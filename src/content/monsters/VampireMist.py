from Level import *

from CommonContent import *

import random




def VampireMist():
	unit = Ghost()
	unit.name = "Vampiric Mist"
	unit.asset_name = "ghost_vampire"

	unit.resists[Tags.Fire] = -100
	unit.max_hp = 12
	unit.buffs.append(MatureInto(GreaterVampire, 20))
	unit.is_coward = True

	unit.tags = [Tags.Undead, Tags.Dark]

	return unit


from .Ghost import Ghost
from .GreaterVampire import GreaterVampire
