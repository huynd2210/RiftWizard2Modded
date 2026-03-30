from Level import *

from CommonContent import *

import random




def PolarBear():

	unit = Unit()
	unit.name = "Polar Bear"
	unit.max_hp = 50

	unit.spells.append(Hibernate())
	unit.spells.append(SimpleMeleeAttack(12))

	unit.buffs.append(IcyMetabolism())

	unit.resists[Tags.Ice] = 50
	unit.resists[Tags.Fire] = -50

	unit.tags = [Tags.Ice, Tags.Living]

	return unit


from .Hibernate import Hibernate
from .IcyMetabolism import IcyMetabolism
