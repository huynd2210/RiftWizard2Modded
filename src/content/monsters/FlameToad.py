from Level import *

from CommonContent import *

import random




def FlameToad():

	unit = Unit()
	unit.name = 'Flame Toad'
	unit.sprite.char = 'T'
	unit.sprite.color = Tags.Fire.color
	unit.max_hp = 25

	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Ice] = -100
	
	unit.spells.append(ToadHop())
	unit.spells.append(SimpleRangedAttack(name="Fireball", damage=7, range=6, radius=1, damage_type=Tags.Fire))
	unit.tags = [Tags.Living, Tags.Fire, Tags.Nature]
	return unit


from .ToadHop import ToadHop
