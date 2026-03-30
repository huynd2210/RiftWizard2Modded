from Level import *

from CommonContent import *

import random




def TungstenImp():
	unit = IronImp()
	unit.name = "Tungsten Imp"
	unit.asset_name = "imp_tungsten"
	unit.max_hp = 14
	unit.resists[Tags.Physical] = 90
	unit.resists[Tags.Arcane] = 50
	return unit


from .IronImp import IronImp
