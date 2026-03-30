from Level import *

from CommonContent import *

import random




def WildMan():
	unit = Unit()
	unit.name = "Wild Man"
	unit.asset_name = "werewolf_human"

	unit.max_hp = 8
	unit.is_coward = True

	unit.buffs.append(MatureInto(Werewolf, 20))

	unit.tags = [Tags.Living]
	return unit


from .Werewolf import Werewolf
