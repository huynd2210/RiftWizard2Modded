from Level import *

from CommonContent import *

import random


def Ogre():
	unit = Unit()
	unit.sprite.char = 'O'
	unit.sprite.color = Color(255, 166, 71)
	unit.name = "Ogre"
	unit.description = "A fat and hideous abombination longing to consume the flesh of the young and beautiful"
	unit.max_hp = 45
	unit.spells.append(SimpleMeleeAttack(15))
	unit.tags = [Tags.Living]
	return unit
