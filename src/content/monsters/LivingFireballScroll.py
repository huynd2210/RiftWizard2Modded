from Level import *

from CommonContent import *

import random


def LivingFireballScroll():

	unit = Unit()
	unit.name = "Living Scroll of Fireball"
	unit.asset_name = "living_fireball_scroll"

	ball = SimpleRangedAttack(damage=6, range=7, damage_type=Tags.Fire, radius=2)
	
	unit.spells.append(ball)
	ball.suicide = True

	unit.flying = True

	unit.max_hp = 5

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Fire] = 100

	unit.tags = [Tags.Arcane, Tags.Fire, Tags.Construct]

	return unit
