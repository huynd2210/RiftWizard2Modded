from Level import *

from CommonContent import *

import random




def DeathSnake():

	unit = Unit()
	unit.max_hp = 9
	unit.name = "Death Snake"
	unit.asset_name = "deathchill_snake"

	unit.resists[Tags.Dark] = 100

	spark = SimpleRangedAttack(damage=5, beam=True, range=5, damage_type=Tags.Dark, cool_down=2)
	spark.name = "Darkness"
	melee = SimpleMeleeAttack(4, buff=Poison, buff_duration=10)
	melee.name = "Bite"
	unit.spells = [spark, melee]

	unit.tags = [Tags.Dark, Tags.Living]
	return unit


from .Snake import Snake
