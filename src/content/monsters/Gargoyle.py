from Level import *

from CommonContent import *

import random




def Gargoyle():
	unit = Unit()
	unit.name = "Gargoyle"
	unit.flying = True
	unit.tags = [Tags.Metallic, Tags.Construct, Tags.Dark]
	unit.spells.append(SimpleMeleeAttack(12))
	unit.buffs.append(RespawnAs(GargoyleStatue))
	unit.max_hp = 40
	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Holy] = -50
	return unit


from .GargoyleStatue import GargoyleStatue
