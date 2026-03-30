from Level import *

from CommonContent import *

import random


def FaeSniper():
	unit = Unit()
	unit.name = "Fae Huntsman"
	unit.asset_name = "fae_marksman"
	unit.max_hp = 9

	unit.shields = 1
	unit.tags = [Tags.Arcane, Tags.Living]
	unit.resists[Tags.Arcane] = 50

	bow = SimpleRangedAttack(damage=1, range=10, proj_name="kobold_arrow", buff=Silence, buff_duration=3)
	unit.spells = [bow]

	return unit
