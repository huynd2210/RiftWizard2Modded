from Level import *

from CommonContent import *

import random


def Ghost():
	unit = Unit()
	unit.sprite.char = 'g'
	unit.sprite.color = Color(220, 220, 220)
	unit.name = "Ghost"
	unit.description = "A Malevolent spirit"
	unit.max_hp = 4
	unit.resists[Tags.Physical] = 100
	unit.resists[Tags.Dark] = 50
	unit.buffs.append(TeleportyBuff())
	unit.spells.append(SimpleMeleeAttack(1, damage_type=Tags.Dark))
	unit.flying = True
	unit.tags = [Tags.Dark, Tags.Undead]
	return unit
