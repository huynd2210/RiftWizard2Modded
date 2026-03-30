from Level import *

from CommonContent import *

import random


def EvilFairy():
	unit = Unit()
	unit.sprite.char = 'f'
	unit.sprite.color = Color(252, 141, 249)
	unit.name = "Evil Faery"
	unit.flying = True
	unit.description = "A capricious creature who delights in providing comfort to evil beings"
	unit.max_hp = 9
	unit.shields = 1
	unit.buffs.append(TeleportyBuff(chance=.5))
	unit.spells.append(HealAlly(heal=7, range=6))
	unit.spells.append(SimpleRangedAttack(damage=2, range=4, damage_type=Tags.Arcane))
	unit.tags = [Tags.Nature, Tags.Arcane, Tags.Living]
	unit.resists[Tags.Arcane] = 50
	return unit
