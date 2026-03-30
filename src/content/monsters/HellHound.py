from Level import *

from CommonContent import *

import random


def HellHound():
	unit = Unit()
	unit.sprite.char = 'h'
	unit.sprite.color = unit.sprite.color = Color(200, 60, 70)
	unit.name = "Hell Hound"
	unit.max_hp = 19
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Dark] = 50
	unit.spells.append(SimpleMeleeAttack(damage=6, damage_type=Tags.Fire))
	unit.spells.append(LeapAttack(damage=6, damage_type=Tags.Fire, range=4))
	unit.buffs.append(Thorns(4, Tags.Fire))
	unit.tags = [Tags.Demon, Tags.Fire]
	return unit
