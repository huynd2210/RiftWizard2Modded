from Level import *

from CommonContent import *

import random




def Banshee():
	unit = Unit()
	unit.name = "Wailing Banshee"

	unit.max_hp = 81

	unit.tags = [Tags.Undead, Tags.Dark]
	unit.asset_name = 'banshee'
	
	unit.spells.append(SimpleMeleeAttack(9, damage_type=Tags.Dark))
	unit.buffs.append(BansheeFearAura())

	return unit


from .BansheeFearAura import BansheeFearAura
