from Level import *

from CommonContent import *

import random




def Mycobeast():
	unit = Unit()
	unit.name = "Mycobeast"

	unit.max_hp = 31

	# TODO- better mycobeast sprite
	unit.asset_name = "spore_beast_toxic"

	unit.buffs.append(GeneratorBuff(GreenMushboom, .1))
	unit.buffs.append(GeneratorBuff(GreyMushboom, .1))
	unit.buffs.append(RegenBuff(1))

	unit.spells.append(SimpleMeleeAttack(8))

	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Poison] = 100

	unit.tags = [Tags.Living, Tags.Nature]

	return unit


from .GeneratorBuff import GeneratorBuff
from .GreenMushboom import GreenMushboom
from .GreyMushboom import GreyMushboom
