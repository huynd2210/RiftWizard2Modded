from Level import *

from CommonContent import *

import random




def IceDrake():
	unit = Unit()
	unit.name = "Ice Drake"
	unit.max_hp = 38
	unit.flying = True
	unit.spells.append(IceBreath())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Fire] = -50
	unit.tags = [Tags.Dragon, Tags.Living, Tags.Ice]
	return unit


from .IceBreath import IceBreath
