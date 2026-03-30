from Level import *

from CommonContent import *

import random




def IronImpGiant():
	unit = IronImp()
	unit.name = "Giant Iron Imp"
	unit.asset_name = "iron_imp_giant"
	unit.max_hp = 33
	unit.spells[0].damage = 9
	unit.spells[0].range = 4
	return unit


from .IronImp import IronImp
