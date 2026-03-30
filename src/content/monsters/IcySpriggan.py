from Level import *

from CommonContent import *

import random




def IcySpriggan():
	unit = Spriggan()
	unit.name = "Icy Spriggan"
	unit.asset_name = "spriggan_icy"
	unit.buffs = [RespawnAs(IcySprigganBush)]
	unit.resists[Tags.Ice] = 100
	ice = SimpleRangedAttack(damage=3, range=4, damage_type=Tags.Ice)
	ice.name = "Ice"
	unit.spells = [ice]

	return unit


from .IcySprigganBush import IcySprigganBush
from .Spriggan import Spriggan
