from Level import *

from CommonContent import *

import random




def DeathchillChimera():

	unit = Unit()
	unit.max_hp = 26

	unit.resists[Tags.Dark] = 75
	unit.resists[Tags.Ice] = 75

	unit.name = "Deathchill Chimera"

	fire = SimpleRangedAttack(damage=5, beam=True, range=5, damage_type=Tags.Ice, cool_down=2)
	fire.name = "Ice"
	spark = SimpleRangedAttack(damage=5, beam=True, range=5, damage_type=Tags.Dark, cool_down=2)
	spark.name = "Darkness"
	unit.spells = [fire, spark]
	unit.tags = [Tags.Dark, Tags.Ice, Tags.Living]

	unit.buffs.append(RespawnAs(IceLion))
	unit.buffs.append(RespawnAs(DeathSnake))

	return unit


from .DeathSnake import DeathSnake
from .IceLion import IceLion
