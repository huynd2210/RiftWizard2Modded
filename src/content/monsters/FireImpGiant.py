from Level import *

from CommonContent import *

import random




def FireImpGiant():
	unit = FireImp()
	unit.name = "Giant Fire Imp"
	unit.asset_name = "fire_imp_giant"
	unit.max_hp = 33
	unit.spells[0].damage = 9
	unit.spells[0].range = 4
	return unit


from .FireImp import FireImp
