from Level import *

from CommonContent import *

import random




def Bloodghast():

	unit = Ghost()
	unit.name = "Bloodghast"
	unit.asset_name = "blood_ghost"
	unit.spells[0].name = "Frenzy Haunt"
	unit.spells[0].onhit = bloodrage(1)
	unit.spells[0].description = "Gain +2 damage for 10 turns with each attack"

	unit.tags.append(Tags.Demon)

	unit.resists[Tags.Poison] = 100
	unit.resists[Tags.Dark] = 75

	return unit


from .Ghost import Ghost
