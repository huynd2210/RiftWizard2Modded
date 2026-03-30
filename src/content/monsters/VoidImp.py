from Level import *

from CommonContent import *

import random


def VoidImp():
	unit = Unit()
	unit.flying = True
	unit.tags = [Tags.Demon, Tags.Arcane]
	unit.max_hp = 12
	unit.name = "Void Imp"
	unit.asset_name = "imp_aether"
	unit.resists[Tags.Arcane] = 75
	unit.resists[Tags.Dark] = 75

	void = SimpleRangedAttack(damage=3, range=5, damage_type=Tags.Arcane, beam=True, melt=True)
	unit.spells.append(void)
	return unit
