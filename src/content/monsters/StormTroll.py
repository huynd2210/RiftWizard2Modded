from Level import *

from CommonContent import *

import random




def StormTroll():
	unit = Troll()
	unit.asset_name = None
	unit.sprite.color = Tags.Lightning.color
	unit.name = "Storm Troll"
	unit.description = "A troll touched by thunder spirits.  Storm clouds form in its wake."
	unit.resists[Tags.Lightning] = 100
	unit.buffs.append(CloudGeneratorBuff(StormCloud, radius=3, chance=.1))
	unit.tags = [Tags.Living, Tags.Lightning]
	return unit


from .Troll import Troll
