from Level import *

from CommonContent import *

import random




def OrcFireShaman():
	unit = Unit()
	unit.sprite.char = 'o'
	unit.sprite.color = Tags.Fire.color
	unit.name = "Orc Pyromancer"
	unit.resists[Tags.Fire] = 50
	unit.max_hp = 26
	unit.spells.append(SimpleMeleeAttack(5))
	unit.spells.append(SimpleRangedAttack(name='Fireball', damage=8, damage_type=Tags.Fire, range=7, radius=2))
	unit.tags = [Tags.Living]
	return unit


from .Orc import Orc
