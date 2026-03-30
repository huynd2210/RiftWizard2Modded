from Level import *

from CommonContent import *

import random




def BlackCat():
	unit = Unit()
	unit.tags = [Tags.Living, Tags.Dark]
	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Holy] = -50
	unit.name = "Cursed Cat"
	unit.asset_name = "accursed_cat"
	unit.spells.append(SimpleMeleeAttack(2))
	unit.max_hp = 7
	unit.buffs.append(ReincarnationBuff(1))
	unit.buffs.append(VengeanceBuff(Tags.Dark, 7))
	return unit


from .VengeanceBuff import VengeanceBuff
