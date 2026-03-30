from Level import *

from CommonContent import *

import random


def FlyCloud():
	unit = Unit()
	unit.name = "Fly Swarm"
	unit.asset_name = "fly_swarm"
	unit.tags = [Tags.Living, Tags.Dark]
	unit.max_hp = 6
	unit.resists[Tags.Physical] = 75
	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Ice] = -50
	unit.flying = 1
	unit.spells.append(SimpleMeleeAttack(1))
	return unit
