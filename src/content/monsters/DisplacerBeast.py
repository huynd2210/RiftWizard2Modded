from Level import *

from CommonContent import *

import random


def DisplacerBeast():
	unit = Unit()
	unit.sprite.char = 'd'
	unit.sprite.color = Color(217, 102, 255)
	unit.name = "Displacer Beast"
	unit.description = "A teleporting cat"
	unit.max_hp = 10
	unit.spells.append(SimpleMeleeAttack(3))
	unit.buffs.append(TeleportyBuff(flash=True))
	unit.tags = [Tags.Living, Tags.Arcane, Tags.Nature]
	unit.resists[Tags.Arcane] = 50
	return unit
