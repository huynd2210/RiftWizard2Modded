from Level import *

from CommonContent import *

import random




def GoldSkull():

	unit = GiantSkull()
	unit.name = "Golden Skull"
	unit.asset_name = "giant_skull_gilded"
	unit.shields = 2

	unit.tags.append(Tags.Holy)
	unit.tags.append(Tags.Metallic)

	holybeam = SimpleRangedAttack(damage=13, damage_type=Tags.Holy, range=14, beam=True)
	holybeam.name = "Wrath Gaze"
	holybeam.cool_down = 2
	
	heal = HealAlly(heal=13, range=14)
	heal.cool_down = 2

	unit.spells = [holybeam, heal]

	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Holy] = 50
	
	return unit


from .GiantSkull import GiantSkull
