from Level import *

from CommonContent import *

import random




def ChaosChimera():

	unit = Unit()
	unit.max_hp = 26

	unit.resists[Tags.Fire] = 75
	unit.resists[Tags.Lightning] = 75

	unit.name = "Chaos Chimera"

	fire = SimpleRangedAttack(damage=5, range=5, damage_type=Tags.Fire, cool_down=2)
	fire.name = "Fire"
	spark = SimpleRangedAttack(damage=5, range=5, damage_type=Tags.Lightning, cool_down=2)
	spark.name = "Lightning"
	unit.spells = [fire, spark]
	unit.tags = [Tags.Fire, Tags.Lightning, Tags.Living]

	unit.buffs.append(RespawnAs(RedLion))
	unit.buffs.append(RespawnAs(GoldenSnake))

	return unit


from .GoldenSnake import GoldenSnake
from .RedLion import RedLion
