from Level import *

from CommonContent import *

import random




def VampireBat():
	unit = Unit()
	unit.name = "Vampire Bat"
	unit.asset_name = "bat_vampire"
	unit.max_hp = 4
	unit.flying = True
	
	unit.resists[Tags.Dark] = 100
	unit.tags = [Tags.Undead, Tags.Dark]
	unit.is_coward = True

	unit.buffs.append(MatureInto(Vampire, 20))
	return unit


from .Bat import Bat
from .Vampire import Vampire
