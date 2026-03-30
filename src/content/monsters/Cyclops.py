from Level import *

from CommonContent import *

import random


def Cyclops():
	unit = Unit()
	unit.sprite.char = 'G'
	unit.sprite.color = Color(180, 180, 185)
	unit.name = "Cyclops"
	unit.max_hp = 55
	boulder = SimpleRangedAttack(damage=12, damage_type=Tags.Physical, range=10, radius=1)
	boulder.cool_down = 5
	boulder.onhit = lambda caster, target: target.apply_buff(Stun(), 1)
	boulder.cooldown = 6
	boulder.name = "Throw boulder"
	boulder.description = "Stuns for 1 turn"
	unit.spells.append(boulder)
	unit.spells.append(SimpleMeleeAttack(9))
	unit.tags = [Tags.Living]
	return unit
