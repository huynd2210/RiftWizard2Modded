from Level import *

from CommonContent import *

import random


def Centaur():
	unit = Unit()
	unit.name = "Centaur"
	unit.max_hp = 15
	
	javalin = SimpleRangedAttack(damage=5, range=5)
	javalin.cool_down = 8
	javalin.name = "Throw Spear"
	unit.spells.append(javalin)
	
	trample = SimpleMeleeAttack(4, trample=True)
	trample.name = "Trample"
	unit.spells.append(trample)
	
	leap = LeapAttack(damage=4, damage_type=Tags.Physical, range=4)
	leap.name = "Leap"
	leap.cool_down = 3
	unit.spells.append(leap)

	unit.tags = [Tags.Living]
	return unit
