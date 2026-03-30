from Level import *

from CommonContent import *

import random

from .FlyCloud import FlyCloud
from .GeneratorBuff import GeneratorBuff


def BagOfBugs(spawn=FlyCloud):
	unit = Unit()
	unit.name = "Bag of Bugs"
	unit.max_hp = 16

	unit.spells.append(SimpleMeleeAttack(4))
	unit.buffs.append(SpawnOnDeath(spawn, 4))

	unit.tags = [Tags.Dark, Tags.Construct]

	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Physical] = 25
	unit.resists[Tags.Fire] = -100

	unit.buffs.append(GeneratorBuff(spawn, .05))

	return unit
