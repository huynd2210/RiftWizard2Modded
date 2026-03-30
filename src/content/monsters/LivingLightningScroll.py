from Level import *

from CommonContent import *

import random


def LivingLightningScroll():

	unit = Unit()
	unit.name = "Living Scroll of Lightning"
	unit.asset_name = "living_lightning_scroll"

	bolt = SimpleRangedAttack(damage=6, range=10, damage_type=Tags.Lightning, beam=True)

	unit.spells.append(bolt)
	bolt.suicide = True

	unit.flying = True

	unit.max_hp = 5

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Lightning] = 100

	unit.tags = [Tags.Arcane, Tags.Lightning, Tags.Construct]

	return unit
