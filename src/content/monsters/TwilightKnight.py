from Level import *

from CommonContent import *

import random




def TwilightKnight():
	unit = Unit()
	unit.name = "Twilight Knight"

	unit.max_hp = 195
	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Holy] = 100

	melee = SimpleMeleeAttack(damage=11, damage_type=Tags.Dark)	

	def drain(caster, target):
		if Tags.Living in target.tags:
			drain_max_hp(target, 7)

	melee.name = "Wight Blade"
	melee.description = "Living targets lose 7 max hp"

	melee.onhit = drain

	blast = FalseProphetHolyBlast()
	blast.cool_down = 3
	blast.damage = 14

	unit.spells = [blast, melee]

	unit.tags = [Tags.Dark, Tags.Holy, Tags.Living]

	unit.buffs.append(ReincarnationBuff(1))
	return unit


from .FalseProphetHolyBlast import FalseProphetHolyBlast
