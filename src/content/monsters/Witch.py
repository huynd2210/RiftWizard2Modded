from Level import *

from CommonContent import *

import random




def Witch():

	unit = Unit()
	unit.sprite.char = 'w'
	unit.sprite.color = Tags.Dark.color
	unit.name = "Witch"

	unit.max_hp = 13
	unit.flying = True

	ghosty = SimpleSummon(Ghost, num_summons=1, duration=10, cool_down=5)
	deathbolt = SimpleRangedAttack(damage=3, range=5, damage_type=Tags.Dark)

	unit.spells.append(ghosty)
	unit.spells.append(deathbolt)

	unit.asset_name = 'witch'

	unit.tags = [Tags.Living, Tags.Dark]
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Holy] = -50
	return unit


from .Ghost import Ghost
