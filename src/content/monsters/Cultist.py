from Level import *

from CommonContent import *

import random




def Cultist():
	unit = Unit()
	unit.name = "Cultist"
	unit.max_hp = 10

	unit.spells.append(CultistPain())

	unit.tags = [Tags.Living, Tags.Dark]
	
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Holy] = -50

	return unit


from .CultistPain import CultistPain
