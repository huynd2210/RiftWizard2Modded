from Level import *

from CommonContent import *

import random


def Bat():
	unit = Unit()
	unit.name = "Bat"
	unit.max_hp = 4
	unit.flying = True
	unit.spells.append(SimpleMeleeAttack(2))
	unit.tags = [Tags.Living, Tags.Dark]
	return unit
