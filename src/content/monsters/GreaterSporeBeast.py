from Level import *

from CommonContent import *

import random




def GreaterSporeBeast():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(50, 220, 50)
	unit.name = "Greater Spore Beast"
	unit.max_hp = 65
	unit.buffs.append(SporeBeastBuff())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.tags = [Tags.Living, Tags.Nature]
	return unit


from .SporeBeastBuff import SporeBeastBuff
