from Level import *

from CommonContent import *

import random




def VolcanoTurtle():
	unit = Unit()

	unit.name = "Volcano Turtle"

	unit.sprite.char = 'T'
	unit.sprite.color = Tags.Fire.color

	unit.max_hp = 95

	unit.resists[Tags.Fire] = 100

	unit.buffs.append(TurtleBuff())
	unit.buffs.append(VolcanoTurtleBuff())

	unit.spells.append(SimpleMeleeAttack(damage=20))
	unit.tags = [Tags.Nature, Tags.Fire, Tags.Demon]
	return unit


from .TurtleBuff import TurtleBuff
from .VolcanoTurtleBuff import VolcanoTurtleBuff
