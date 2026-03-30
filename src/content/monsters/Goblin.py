from Level import *

from CommonContent import *

import random


def Goblin():
	unit = Unit()
	unit.sprite.char = 'g'
	unit.sprite.color = Color(0, 170, 0)
	unit.name = "Goblin"
	unit.max_hp = 7
	unit.spells.append(SimpleMeleeAttack(2))
	unit.tags = [Tags.Living]
	return unit
