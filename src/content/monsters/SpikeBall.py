from Level import *

from CommonContent import *

import random


def SpikeBall():
	unit = Unit()
	unit.name = "Rolling Spike Ball"
	unit.max_hp = 60
	unit.spells.append(SimpleMeleeAttack(9, trample=True))
	unit.buffs.append(Thorns(6))
	unit.tags = [Tags.Construct, Tags.Metallic]
	return unit
