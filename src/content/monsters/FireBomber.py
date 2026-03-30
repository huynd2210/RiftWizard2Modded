from Level import *

from CommonContent import *

import random




def FireBomber():
	unit = Unit()
	unit.sprite.char = 'f'
	unit.sprite.color = Tags.Fire.color
	unit.name = "Fire Bomber"
	unit.description = "Explodes on death, dealing fire damage"
	unit.max_hp = 1
	unit.buffs.append(FireBomberBuff())
	unit.spells.append(FireBomberSuicide())
	unit.tags = [Tags.Fire]
	return unit


from .FireBomberBuff import FireBomberBuff
from .FireBomberSuicide import FireBomberSuicide
