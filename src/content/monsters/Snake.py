from Level import *

from CommonContent import *

import random


def Snake():

	snek = Unit()
	snek.name = "Snake"
	snek.max_hp = 9
	snek.spells.append(SimpleMeleeAttack(3, buff=Poison, buff_duration=5))

	snek.resists[Tags.Ice] = -50

	snek.tags = [Tags.Living, Tags.Nature]

	return snek
