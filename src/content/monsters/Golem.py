from Level import *

from CommonContent import *

import random


def Golem():
	unit = Unit()
	unit.sprite.char = 'G'
	unit.sprite.color = Color(140, 140, 145)
	unit.name = "Golem"
	unit.max_hp = 25
	unit.description = "An animated creation of stone and steel"
	unit.spells.append(SimpleMeleeAttack(8))
	unit.tags = [Tags.Construct, Tags.Metallic]
	return unit
