from Level import *

from CommonContent import *

import random




def FairyIce():
	unit = EvilFairy()
	unit.name = "Ice Faery"
	unit.asset_name = "faery_ice"

	icebolt = SimpleRangedAttack(damage=2, range=4, damage_type=Tags.Ice, buff=FrozenBuff, buff_duration=1)
	icebolt.name = "Freezing Bolt"

	unit.spells = [HealAlly(heal=7, range=6), icebolt]
	unit.tags.append(Tags.Ice)
	unit.resists[Tags.Ice] = 100
	return unit


from .EvilFairy import EvilFairy
