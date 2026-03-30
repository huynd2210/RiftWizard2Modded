from Level import *

from CommonContent import *

import random




def Treant():

	unit = Unit()
	unit.name = "Treant"
	unit.asset_name = "cyclops_tree"

	unit.max_hp = 37

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100

	unit.spells.append(Regrow())
	unit.spells.append(SimpleMeleeAttack(8))

	unit.tags = [Tags.Nature, Tags.Living]

	return unit


from .Regrow import Regrow
