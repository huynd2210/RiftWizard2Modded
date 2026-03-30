from Level import *

from CommonContent import *

import random




def BrainBush():
	unit = Unit()
	unit.name = "Brain Tree"
	unit.max_hp = 65

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100
	unit.resists[Tags.Ice] = -50

	unit.spells.append(SimpleRangedAttack(damage=3, damage_type=Tags.Arcane, range=12))

	unit.buffs.append(GeneratorBuff(BrainSapling, .2))

	unit.tags = [Tags.Arcane, Tags.Nature]

	unit.stationary = True
	return unit


from .BrainSapling import BrainSapling
from .GeneratorBuff import GeneratorBuff
