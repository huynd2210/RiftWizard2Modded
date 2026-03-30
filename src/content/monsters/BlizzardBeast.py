from Level import *

from CommonContent import *

import random




def BlizzardBeast():
	unit = Unit()
	unit.sprite.char = 'S'
	unit.sprite.color = Color(50, 160, 50)
	unit.name = "Blizzard Beast"
	unit.max_hp = 35
	unit.buffs.append(BlizzardBeastBuff())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.tags = [Tags.Living, Tags.Nature, Tags.Ice]
	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Fire] = -50
	return unit


from .BlizzardBeastBuff import BlizzardBeastBuff
