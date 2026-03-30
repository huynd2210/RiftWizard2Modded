from Level import *

from CommonContent import *

import random


def FleshFiend():
	unit = Unit()
	unit.name = "Flesh Fiend"
	unit.asset_name = 'fleshy_mass'
	unit.max_hp = 431

	unit.buffs.append(RegenBuff(21))
	unit.spells.append(SimpleMeleeAttack(19))
	unit.tags = [Tags.Demon, Tags.Living]

	unit.resists[Tags.Physical] = -50

	return unit
