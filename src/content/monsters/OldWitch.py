from Level import *

from CommonContent import *

import random




def OldWitch():

	unit = Unit()
	unit.sprite.char = 'W'
	unit.sprite.color = Tags.Dark.color
	unit.name = "Old Witch"

	unit.max_hp = 24

	ghosty = SimpleSummon(Ghost, num_summons=2, duration=10, cool_down=5)

	lifedrain = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Dark, drain=True)
	lifedrain.name = "Life Drain"

	unit.spells.append(ghosty)
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Living, Tags.Dark]
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Holy] = -50
	return unit


from .Ghost import Ghost
from .Witch import Witch
