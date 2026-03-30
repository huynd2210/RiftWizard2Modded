from Level import *

from CommonContent import *

import random




def ChaosQuill():
	unit = Unit()
	unit.name = "Chaos Quill"

	unit.max_hp = 15
	unit.shields = 6

	unit.spells.append(WriteChaosScrolls())

	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Lightning] = 75
	unit.resists[Tags.Arcane] = 100

	unit.stationary = True
	unit.flying = True
	unit.tags = [Tags.Chaos, Tags.Arcane, Tags.Construct]
	unit.buffs.append(TeleportyBuff(chance=.1, radius=5))
	return unit


from .WriteChaosScrolls import WriteChaosScrolls
