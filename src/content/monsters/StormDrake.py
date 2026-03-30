from Level import *

from CommonContent import *

import random




def StormDrake():
	unit = Unit()
	unit.sprite.char = 'D'
	unit.sprite.color = Color(190, 190, 250)
	unit.name = "Storm Drake"
	unit.description = "Breathes stormclouds"
	unit.max_hp = 38
	unit.flying = True
	unit.spells.append(StormBreath())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.resists[Tags.Lightning] = 100
	unit.tags = [Tags.Dragon, Tags.Living, Tags.Lightning]
	return unit


from .StormBreath import StormBreath
