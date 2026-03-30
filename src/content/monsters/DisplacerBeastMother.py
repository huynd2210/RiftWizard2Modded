from Level import *

from CommonContent import *

import random




def DisplacerBeastMother():
	unit = DisplacerBeast()
	unit.sprite.char = 'D'
	unit.name = "Displacer Broodmother"
	unit.spells[0].damage = 12
	unit.max_hp = 72
	unit.description = "Mother of displacer beasts"
	unit.buffs.append(GeneratorBuff(DisplacerBeast, .1))
	unit.tags = [Tags.Living, Tags.Arcane]
	return unit


from .DisplacerBeast import DisplacerBeast
from .GeneratorBuff import GeneratorBuff
