from Level import *

from CommonContent import *

import random




def Spriggan():

	unit = Unit()
	unit.name = "Spriggan"

	unit.max_hp = 9

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100

	unit.buffs.append(RespawnAs(ThornPlant))
	unit.spells.append(SimpleMeleeAttack(2))

	unit.tags = [Tags.Living, Tags.Nature]
	return unit


from .ThornPlant import ThornPlant
