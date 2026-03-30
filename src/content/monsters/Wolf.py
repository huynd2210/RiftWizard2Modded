from Level import *

from CommonContent import *

import random


def Wolf():

	wolf = Unit()
	wolf.max_hp = 9
	
	wolf.sprite.char = 'w'
	wolf.sprite.color = Color(102, 77, 51)
	wolf.name = "Wolf"
	wolf.description = "A medium sized beast"
	wolf.spells.append(SimpleMeleeAttack(5))

	wolf.spells.append(LeapAttack(damage=5, damage_type=Tags.Physical, range=4))

	wolf.tags = [Tags.Living, Tags.Nature]

	return wolf
