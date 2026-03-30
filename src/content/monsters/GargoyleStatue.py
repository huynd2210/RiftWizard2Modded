from Level import *

from CommonContent import *

import random




def GargoyleStatue():
	unit = Unit()
	unit.name = "Gargoyle Statue"
	unit.max_hp = 30
	unit.tags = [Tags.Metallic, Tags.Construct, Tags.Dark]
	unit.buffs.append(MatureInto(Gargoyle, 10))
	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Holy] = -50
	unit.stationary = True
	return unit


from .Gargoyle import Gargoyle
