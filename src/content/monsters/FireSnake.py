from Level import *

from CommonContent import *

import random




def FireSnake():

	unit = Unit()
	unit.max_hp = 9
	unit.name = "Fire Snake"
	unit.asset_name = "starfire_snake"

	unit.resists[Tags.Fire] = 100

	fire = SimpleRangedAttack(damage=5, radius=2, range=5, damage_type=Tags.Fire, cool_down=2)
	fire.name = "Fire"
	melee = SimpleMeleeAttack(4, buff=Poison, buff_duration=10)
	melee.name = "Bite"
	unit.spells = [fire, melee]

	unit.tags = [Tags.Fire, Tags.Living]
	return unit


from .Snake import Snake
