from Level import *

from CommonContent import *

import random




def GreenGorgon():

	unit = Unit()
	unit.sprite.char = 'G'
	unit.sprite.color = Tags.Construct.color
	unit.asset_name = 'poison_gorgon'
	unit.name = 'Green Gorgon'

	unit.max_hp = 66

	unit.spells.append(GreenGorgonBreath())
	unit.spells.append(SimpleMeleeAttack(damage=13))
	
	unit.tags = [Tags.Poison, Tags.Living]
	unit.resists[Tags.Poison] = 100
	return unit


from .GreenGorgonBreath import GreenGorgonBreath
