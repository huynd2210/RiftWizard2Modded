from Level import *

from CommonContent import *

import random


def BoneShambler(HP=32):
	unit = Unit()
	unit.sprite.char = 'B'
	unit.sprite.color = Color(201, 213, 214)
	unit.max_hp = HP
	unit.resists[Tags.Dark] = 100

	if HP >= 256:
		unit.name = "Bone Shambler Megalith"
	elif HP >= 64:
		unit.name = "Towering Bone Shambler"
	elif HP > 8:
		unit.name = "Bone Shambler"
	else:
		unit.name = "Bone Shambler Fragment"


	unit.description = "A disgusting mass of bone, animated by dark magic."
	if HP >= 8:
		unit.description += "  Splits into smaller chunks when destroyed."
		unit.buffs.append(SplittingBuff(spawner=lambda : BoneShambler(unit.max_hp // 2), children=2))

	unit.spells.append(SimpleMeleeAttack(HP // 4))
	unit.tags = [Tags.Undead]
	return unit
