from Level import *

from CommonContent import *

import random




def WaterElemental():
	unit = Unit()
	unit.tags = [Tags.Nature]
	unit.name = 'Water Elemental'

	unit.max_hp = 40

	trample = SimpleMeleeAttack(9, trample=True, buff=SoakedBuff, buff_duration=3)

	unit.resists[Tags.Fire] = 50
	unit.resists[Tags.Ice] = 50
	unit.resists[Tags.Physical] = 75

	unit.spells.append(trample)
	unit.buffs = [WaterElementalRegenBuff()]

	return unit


from .WaterElementalRegenBuff import WaterElementalRegenBuff
