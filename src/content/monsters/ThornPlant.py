from Level import *

from CommonContent import *

import random




def ThornPlant():
	unit = Unit()
	unit.name = "Spriggan Bush"
	unit.max_hp = 3

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100

	unit.spells.append(SimpleMeleeAttack(3))
	unit.stationary = True
	unit.tags = [Tags.Nature]

	unit.buffs.append(MatureInto(Spriggan, random.randint(10, 20)))

	return unit


from .Spriggan import Spriggan
