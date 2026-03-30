from Level import *

from CommonContent import *

import random


def Raven():

	unit = Unit()
	unit.name = "Raven"
	unit.max_hp = 13
	unit.flying = True

	peck = SimpleMeleeAttack(damage=3, buff=BlindBuff, buff_duration=3)
	peck.name = 'Peck'
	unit.spells.append(peck)

	unit.resists[Tags.Dark] = 50

	unit.tags = [Tags.Living, Tags.Dark]

	return unit
