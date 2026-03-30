from Level import *

from CommonContent import *

import random




def GiantFlamingSkull():
	unit = GiantSkull()
	
	unit.name = "Giant Flaming Skull"
	unit.asset_name = "giant_flaming_skull"
	
	fireball = SimpleRangedAttack(damage=25, damage_type=Tags.Fire, range=7, radius=4)
	fireball.name = "Giant Fireball"
	fireball.cool_down = 4

	unit.spells.append(fireball)

	unit.resists[Tags.Fire] = 100
	unit.tags.append(Tags.Fire)
	return unit


from .GiantSkull import GiantSkull
