from Level import *

from CommonContent import *

import random


def FaeArcanist():
	unit = Unit()
	unit.sprite.char = 'f'
	unit.sprite.color = Tags.Arcane.color
	unit.name = "Faery Arcanist"
	unit.max_hp = 15
	unit.shields = 2
	unit.buffs.append(TeleportyBuff(chance=.7))
	unit.buffs.append(ShieldRegenBuff(2, 3))
	unit.spells.append(HealAlly(heal=9, range=6))

	blast = SimpleRangedAttack(damage=4, range=5, radius=1, damage_type=Tags.Arcane, onhit=remove_buff)
	blast.name = "Arcane Blast"
	blast.description = "Removes 1 buff"

	unit.spells.append(blast)

	unit.resists[Tags.Arcane] = 50

	unit.tags = [Tags.Nature, Tags.Arcane, Tags.Living]
	return unit
