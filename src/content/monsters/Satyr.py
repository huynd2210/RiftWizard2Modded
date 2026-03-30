from Level import *

from CommonContent import *

import random




def Satyr():
	unit = Unit()
	unit.name = "Satyr"
	unit.max_hp = 19

	unit.tags = [Tags.Living, Tags.Nature]

	unit.spells = [SimpleMeleeAttack(3), SatyrWineSpell()]

	return unit


from .SatyrWineSpell import SatyrWineSpell
