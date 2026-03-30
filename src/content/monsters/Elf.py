from Level import *

from CommonContent import *

import random


def Elf():
	unit = Unit()
	unit.name = "Aelf"
	unit.sprite.char = 'e'
	unit.sprite.color = Color(220, 220, 220)
	unit.max_hp = 18
	unit.shields = 1
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Lightning] = 75
	unit.spells.append(SimpleMeleeAttack(damage=10, damage_type=Tags.Dark))
	unit.spells.append(SimpleRangedAttack(damage=6, range=12, damage_type=Tags.Lightning))
	unit.tags = [Tags.Living, Tags.Lightning, Tags.Dark]
	return unit
