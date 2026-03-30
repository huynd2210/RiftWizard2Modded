from Level import *

from CommonContent import *

import random




def GoldDrake():
	unit = Unit()
	unit.sprite.char = 'D'
	unit.sprite.color = Tags.Holy.color
	unit.name = "Gold Drake"
	unit.description = "Breathes holy fire, damaging enemies but healing allies"
	unit.max_hp = 38
	unit.flying = True
	unit.spells.append(HolyBreath())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.resists[Tags.Holy] = 100
	unit.tags = [Tags.Dragon, Tags.Living, Tags.Holy]
	return unit


from .HolyBreath import HolyBreath
