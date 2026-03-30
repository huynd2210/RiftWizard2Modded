from Level import *

from CommonContent import *

import random




def VoidDrake():
	unit = Unit()
	unit.sprite.char = 'D'
	unit.sprite.color = Tags.Arcane.color
	unit.name = "Void Drake"
	unit.description = "Breathes void, destroying walls"
	unit.max_hp = 38
	unit.flying = True
	unit.spells.append(VoidBreath())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.resists[Tags.Arcane] = 100
	unit.tags = [Tags.Dragon, Tags.Living, Tags.Arcane]
	return unit


from .VoidBreath import VoidBreath
