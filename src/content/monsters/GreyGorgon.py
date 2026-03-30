from Level import *

from CommonContent import *

import random




def GreyGorgon():

	unit = Unit()
	unit.sprite.char = 'G'
	unit.sprite.color = Tags.Construct.color
	unit.asset_name = 'Gorgon'
	unit.name = 'Grey Gorgon'

	unit.max_hp = 88

	unit.spells.append(GreyGorgonBreath())
	unit.spells.append(SimpleMeleeAttack(damage=13))
	
	unit.tags = [Tags.Dark, Tags.Living]
	unit.resists[Tags.Physical] = 75
	unit.resists[Tags.Dark] = 75
	return unit


from .GreyGorgonBreath import GreyGorgonBreath
