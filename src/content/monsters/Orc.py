from Level import *

from CommonContent import *

import random


def Orc():
	unit = Unit()
	unit.sprite.char = 'o'
	unit.sprite.color = Color(19, 125, 0)
	unit.name = "Orc"
	unit.max_hp = 20
	unit.spells.append(SimpleMeleeAttack(5))
	unit.tags = [Tags.Living]
	return unit
