from Level import *

from CommonContent import *

import random




def FireSpawner():

	unit = Unit()
	unit.sprite.char = 'R'
	unit.name = "Flame Rift"
	unit.sprite.color = Tags.Fire.color
	unit.max_hp = 30
	unit.stationary = True
	unit.buffs.append(GeneratorBuff(FireBomber, .2))
	unit.buffs.append(TeleportyBuff(chance=.1, radius=8))
	unit.spells.append(SimpleRangedAttack(damage=5, range=7, damage_type=Tags.Fire))
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Ice] = -100
	unit.resists[Tags.Arcane] = 50
	unit.tags = [Tags.Arcane, Tags.Fire]
	return unit


from .FireBomber import FireBomber
from .GeneratorBuff import GeneratorBuff
