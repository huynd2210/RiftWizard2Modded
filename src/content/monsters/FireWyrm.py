from Level import *

from CommonContent import *

import random




def FireWyrm():
	unit = Unit()
	unit.name = "Fire Wyrm"
	unit.asset_name = "wyrm_red"
	unit.max_hp = 75

	unit.spells.append(FireBreath())
	unit.spells.append(SimpleMeleeAttack(14, trample=True))

	unit.buffs.append(RegenBuff(8))

	unit.tags = [Tags.Fire, Tags.Dragon, Tags.Living]

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50

	unit.burrowing = True
	return unit


from .FireBreath import FireBreath
