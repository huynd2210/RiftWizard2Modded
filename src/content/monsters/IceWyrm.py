from Level import *

from CommonContent import *

import random




def IceWyrm():
	unit = Unit()
	unit.name = "Ice Wyrm"
	unit.asset_name = "wyrm_blue"

	unit.max_hp = 75

	unit.spells.append(IceBreath())
	unit.spells.append(SimpleMeleeAttack(14, trample=True))

	unit.tags = [Tags.Ice, Tags.Dragon, Tags.Living]

	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Fire] = -50
	
	unit.buffs.append(RegenBuff(8))

	unit.burrowing = True
	return unit


from .IceBreath import IceBreath
