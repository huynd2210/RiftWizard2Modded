from Level import *

from CommonContent import *

import random




def SpikeBeast():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(50, 160, 50)
	unit.name = "Spike Beast"
	unit.max_hp = 35
	unit.buffs.append(SpikeBeastBuff())
	unit.buffs.append(Thorns(3))
	unit.spells.append(SimpleMeleeAttack(8))
	unit.tags = [Tags.Living, Tags.Nature]
	unit.resists[Tags.Physical] = 75
	return unit


from .SpikeBeastBuff import SpikeBeastBuff
