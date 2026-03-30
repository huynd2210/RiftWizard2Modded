from Level import *

from CommonContent import *

import random


def Elephant():
	unit = Unit()
	unit.max_hp = 24
	unit.name = "Pachyderm"
	unit.asset_name = "elephant"
	unit.tags = [Tags.Nature, Tags.Living]

	unit.spells.append(SimpleMeleeAttack(9, trample=True))
	unit.resists[Tags.Physical] = 50

	return unit
