from Level import *

from CommonContent import *

import random


def Troll():
	unit = Unit()
	unit.asset_name = "green_troll"
	unit.sprite.char = 'T'
	unit.sprite.color = Color(73, 214, 21)
	unit.name = "Troll"
	unit.description = "A big dumb regenerating troll.  Regenerates 5hp per turn.  Regeneration is disabled for one turn upon taking fire damage."
	unit.max_hp = 30
	unit.buffs.append(TrollRegenBuff())
	unit.spells.append(SimpleMeleeAttack(10))
	unit.tags = [Tags.Living]
	return unit
