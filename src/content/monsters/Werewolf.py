from Level import *

from CommonContent import *

import random




def Werewolf():
	unit = Unit()
	unit.name = "Werewolf"
	unit.asset_name = "werewolf_transformed"
	unit.max_hp = 18

	unit.spells.append(SimpleMeleeAttack(6))
	leap = LeapAttack(damage=6, range=4)
	leap.cool_down = 3
	unit.spells.append(leap)

	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Holy] = -50

	unit.buffs.append(RespawnAs(WildMan))

	unit.tags = [Tags.Living, Tags.Nature, Tags.Dark]
	return unit


from .WildMan import WildMan
