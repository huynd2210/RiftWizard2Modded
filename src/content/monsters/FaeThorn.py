from Level import *

from CommonContent import *

import random


def FaeThorn():
	unit = Unit()
	unit.name = "Fae Thorn"
	unit.sprite.char = 't'
	unit.sprite.color = Color(90, 130, 100)

	unit.max_hp = 10
	unit.spells.append(SimpleMeleeAttack(damage=4))
	unit.stationary = 10
	unit.turns_to_death = 6
	unit.tags = [Tags.Nature, Tags.Arcane]
	return unit
