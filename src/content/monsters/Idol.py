from Level import *

from CommonContent import *

import random


def Idol():
	idol = Unit()
	idol.sprite.char = 'I'
	idol.sprite.color = Tags.Construct.color
	idol.asset_name = "idol"

	idol.max_hp = 50
	idol.shields = 2
	idol.stationary = True

	idol.tags = [Tags.Construct]
	idol.resists[Tags.Fire] = 50
	idol.resists[Tags.Lightning] = 50
	idol.resists[Tags.Physical] = 50
	return idol
