from Level import *

from CommonContent import *

import random


def Gremlin():
	unit = Unit()
	unit.name = "Gremlin"
	unit.max_hp = 17
	unit.tags = [Tags.Demon, Tags.Dark]

	melee = SimpleMeleeAttack(4)
	wail = SimpleRangedAttack(damage=1, damage_type=Tags.Dark, range=7, buff=FearBuff, buff_duration=1, cool_down=4)
	wail.name = 'Fear Bolt'

	unit.spells = [wail, melee]

	return unit
