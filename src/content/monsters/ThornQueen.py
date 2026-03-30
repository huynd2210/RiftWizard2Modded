from Level import *

from CommonContent import *

import random




def ThornQueen():

	unit = Unit()

	unit.name = "Fae Queen"
	unit.max_hp = 50
	unit.shields = 2

	unit.resists[Tags.Arcane] = 100

	unit.sprite.char = 'Q'
	unit.sprite.color = Color(252, 141, 249)
	
	unit.spells.append(ThornQueenFairySummonSpell())
	unit.spells.append(SimpleRangedAttack(damage=7, range=4, damage_type=Tags.Arcane))
	unit.flying = True
		
	unit.buffs.append(TeleportyBuff(chance=.5))
	unit.buffs.append(ThornQueenThornBuff())
	unit.buffs.append(HealAuraBuff(heal=6, radius=8))
	unit.buffs.append(ShieldRegenBuff(shield_freq=3, shield_max=2))

	unit.tags = [Tags.Living, Tags.Nature, Tags.Arcane]
	# Summon 4 fae adjacent- 10 turn CD
	# Passive- each turn, if enemy in line of sight, summon thorn
	# Passive- each turn, heal all damaged allies in LOS for 6

	return unit


from .ThornQueenFairySummonSpell import ThornQueenFairySummonSpell
from .ThornQueenThornBuff import ThornQueenThornBuff
