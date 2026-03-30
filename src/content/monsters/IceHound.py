from Level import *

from CommonContent import *

import random


def IceHound():
	unit = Unit()
	unit.name = "Ice Hound"
	unit.max_hp = 19
	unit.resists[Tags.Ice] = 100
	unit.resists[Tags.Dark] = 50
	unit.spells.append(SimpleMeleeAttack(damage=6, damage_type=Tags.Ice))
	unit.spells.append(LeapAttack(damage=6, damage_type=Tags.Ice, range=4))
	unit.buffs.append(Thorns(4, Tags.Ice))
	unit.tags = [Tags.Demon, Tags.Ice]
	return unit
