from Level import *

from CommonContent import *

import random




def Cockatrice():
	unit = Unit()
	unit.sprite.char = 'B'
	unit.sprite.color = Color(50, 255, 50)
	unit.name = "Cockatrice"
	unit.description = "Its gaze turns foes to stone"
	unit.max_hp = 35
	peck = SimpleMeleeAttack(damage=4)
	peck.name = "Peck"
	unit.spells.append(peck)
	unit.spells.append(CockatriceGaze())
	
	unit.flying = True

	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Lightning] = -100
	
	unit.tags = [Tags.Arcane, Tags.Living]
	return unit


from .CockatriceGaze import CockatriceGaze
