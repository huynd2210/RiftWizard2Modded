from Level import *

from CommonContent import *

import random




def BreathStealer():
	unit = DisplacerBeast()

	unit.asset_name = 'breathstealer'
	unit.name = "Breathstealer"

	unit.spells[0] = SimpleMeleeAttack(3, buff=Silence, buff_duration=3)

	return unit


from .DisplacerBeast import DisplacerBeast
