from Level import *

from CommonContent import *

import random


def Minotaur():
	unit = Unit()
	unit.sprite.char = 'M'
	unit.sprite.color = Color(158, 134, 100)
	unit.name = "Minotaur"
	unit.description = "A man with the head of a bull"
	unit.max_hp = 45
	unit.spells.append(SimpleMeleeAttack(damage=8, trample=True))
	unit.spells.append(LeapAttack(damage=12, damage_type=Tags.Physical, range=10, is_leap=False))
	unit.tags = [Tags.Living]
	return unit
