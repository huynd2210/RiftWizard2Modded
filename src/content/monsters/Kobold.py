from Level import *

from CommonContent import *

import random


def Kobold():
	unit = Unit()
	unit.sprite.char = 'k'
	unit.sprite.color = Color(200, 140, 140)
	unit.name = "Kobold"
	unit.description = "A small wretched creature"
	unit.max_hp = 4
	bow = SimpleRangedAttack(damage=1, range=10, proj_name="kobold_arrow")
	bow.name = "Bow"
	bow.cooldown = 2
	unit.spells.append(bow)
	unit.tags = [Tags.Living]
	return unit
