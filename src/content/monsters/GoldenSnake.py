from Level import *

from CommonContent import *

import random




def GoldenSnake():

	unit = Unit()
	unit.max_hp = 9
	unit.name = "Lightning Snake"
	unit.asset_name = "chaos_snake"

	unit.resists[Tags.Lightning] = 100

	spark = SimpleRangedAttack(damage=5, range=5, damage_type=Tags.Lightning, cool_down=2)
	spark.name = "Lightning"
	melee = SimpleMeleeAttack(4, buff=Poison, buff_duration=10)
	unit.spells = [spark, melee]

	unit.tags = [Tags.Lightning, Tags.Living]
	return unit


from .Snake import Snake
