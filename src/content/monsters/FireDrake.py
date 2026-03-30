from Level import *

from CommonContent import *

import random




def FireDrake():
	unit = Unit()
	unit.sprite.char = 'D'
	unit.sprite.color = Color(250, 60, 80)
	unit.name = "Fire Drake"
	unit.description = "Breathes fire"
	unit.max_hp = 38
	unit.flying = True
	unit.spells.append(FireBreath())
	unit.spells.append(SimpleMeleeAttack(8))
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50
	unit.tags = [Tags.Dragon, Tags.Living, Tags.Fire]
	return unit


from .FireBreath import FireBreath
