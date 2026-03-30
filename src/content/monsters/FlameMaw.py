from Level import *

from CommonContent import *

import random


def FlameMaw():
	unit = Unit()
	unit.max_hp = 36

	unit.tags = [Tags.Arcane, Tags.Fire]

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Ice] = -50

	unit.name = "Flame Maw"
	unit.asset_name = 'flamemouth'

	firespell = SimpleRangedAttack(damage=5, damage_type=Tags.Fire, beam=True, range=11, max_channel=4, cool_down=9)
	unit.spells.insert(0, firespell)
	return unit
