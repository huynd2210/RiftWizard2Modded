from Level import *

from CommonContent import *

import random




def FairyGlass():
	unit = EvilFairy()
	unit.name = "Glass Faery"
	unit.asset_name = "faery_glass"

	unit.shields += 1

	glassbolt = SimpleRangedAttack(damage=2, range=4, damage_type=Tags.Arcane, effect=Tags.Glassification, buff=GlassPetrifyBuff, buff_duration=1)
	glassbolt.name = "Glassification Bolt"

	unit.spells = [HealAlly(heal=7, range=6), glassbolt]

	unit.tags.append(Tags.Glass)
	return unit


from .EvilFairy import EvilFairy
