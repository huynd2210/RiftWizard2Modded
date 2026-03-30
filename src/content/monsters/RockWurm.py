from Level import *

from CommonContent import *

import random


def RockWurm():
	unit = Unit()
	unit.max_hp = 25
	unit.name = "Rock Worm"
	unit.asset_name = "sandworm"

	unit.tags = [Tags.Living]

	unit.spells.append(SimpleMeleeAttack(7))

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Lightning] = 50
	unit.resists[Tags.Fire] = 50
	unit.resists[Tags.Ice] = -50

	unit.burrowing = True
	return unit
