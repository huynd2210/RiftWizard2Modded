from Level import *

from CommonContent import *

import random




def VoidSpawner():

	unit = Unit()
	unit.sprite.char = 'R'
	unit.name = "Void Rift"
	unit.sprite.color = Color(195, 42, 224)
	unit.max_hp = 30
	unit.stationary = True
	unit.buffs.append(GeneratorBuff(VoidBomber, .2))
	unit.buffs.append(TeleportyBuff(chance=.1, radius=8))
	unit.spells.append(SimpleRangedAttack(damage=5, range=7, damage_type=Tags.Arcane))
	unit.resists[Tags.Arcane] = 100
	unit.tags = [Tags.Arcane]
	return unit


from .GeneratorBuff import GeneratorBuff
from .VoidBomber import VoidBomber
