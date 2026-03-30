from Level import *

from CommonContent import *

import random




def Dracolich():
	unit = Unit()
	unit.name = "Dracolich"
	unit.asset_name = "bone_drake"
	unit.max_hp = 38
	unit.flying = True
	unit.spells = [LichSealSoulSpell(), DarkBreath(), SimpleMeleeAttack(8)]
	unit.resists[Tags.Dark] = 100
	unit.tags = [Tags.Dragon, Tags.Undead, Tags.Dark]
	return unit


from .DarkBreath import DarkBreath
