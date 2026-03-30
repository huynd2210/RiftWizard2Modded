from Level import *

from CommonContent import *

import random




def VoidBomber():
	unit = Unit()
	unit.sprite.char = 'v'
	unit.sprite.color = Color(195, 42, 224)
	unit.name = "Void Bomber"
	unit.description = "Explodes on death, dealing arcane damage and melting adjacent walls"
	unit.max_hp = 1
	unit.buffs.append(VoidBomberBuff())
	unit.spells.append(VoidBomberSuicide())
	unit.tags = [Tags.Arcane]
	return unit


from .VoidBomberBuff import VoidBomberBuff
from .VoidBomberSuicide import VoidBomberSuicide
