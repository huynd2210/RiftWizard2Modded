from Level import *

from CommonContent import *

import random


def Mantis():

	mantis = Unit()
	mantis.name = "Mantis"
	mantis.max_hp = 4

	mantis.spells.append(SimpleMeleeAttack(damage=3))
	mantis.spells.append(LeapAttack(damage=3, range=4))	

	mantis.tags = [Tags.Living]

	return mantis
