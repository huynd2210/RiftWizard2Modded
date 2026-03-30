from Level import *

from CommonContent import *

import random




def IcySprigganBush():
	unit = ThornPlant()
	unit.name = "Icy Spriggan Bush"
	unit.asset_name = "spriggan_bush_icy"

	ice = SimpleRangedAttack(damage=3, range=4, damage_type=Tags.Ice)
	ice.name = "Ice"
	unit.spells.append(ice)
	return unit


from .Spriggan import Spriggan
from .ThornPlant import ThornPlant
