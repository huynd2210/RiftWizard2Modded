from Level import *

from CommonContent import *

import random




def SporeBeast():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(50, 160, 50)
	unit.name = "Spore Beast"
	unit.max_hp = 25
	unit.buffs.append(SporeBeastBuff())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.tags = [Tags.Living, Tags.Nature]
	return unit


from .SporeBeastBuff import SporeBeastBuff
