from Level import *

from CommonContent import *

import random




def ButterflyDemon():

	unit = Unit()
	unit.name = "Butterfly Demon"
	unit.sprite.char = 'B'
	unit.sprite.color = Color(255, 50, 100)
	unit.flying = True
	unit.max_hp = 50
	unit.shields = 3
	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Lightning] = 100
	unit.resists[Tags.Ice] = -50
	
	unit.buffs.append(TeleportyBuff())

	unit.spells.append(MonsterVoidBeam())
	unit.spells.append(ButterflyLightning())
	unit.spells.append(SimpleMeleeAttack(4))
	unit.tags = [Tags.Demon, Tags.Nature, Tags.Arcane, Tags.Lightning]
	return unit


from .ButterflyLightning import ButterflyLightning
from .MonsterVoidBeam import MonsterVoidBeam
