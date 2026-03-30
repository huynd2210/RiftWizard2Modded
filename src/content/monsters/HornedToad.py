from Level import *

from CommonContent import *

import random




def HornedToad():

	unit = Unit()
	unit.name = 'Horned Toad'
	unit.sprite.char = 'T'
	unit.sprite.color = Color(255, 200, 50)
	unit.max_hp = 18

	tongue_attack = PullAttack(damage=2, range=4, color=Tags.Tongue.color)
	tongue_attack.name = "Tongue Lash"
	unit.spells.append(ToadHop())
	unit.spells.append(SimpleMeleeAttack(damage=8))
	unit.spells.append(tongue_attack)
	unit.tags = [Tags.Living, Tags.Nature]
	unit.resists[Tags.Ice] = -50
	return unit


from .ToadHop import ToadHop
