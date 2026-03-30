from Level import *

from CommonContent import *

import random




def EarthTroll():
	unit = Troll()
	unit.asset_name = "troll"
	unit.name = "Earth Troll"
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = 50
	unit.resists[Tags.Lightning] = 50
	return unit


from .Troll import Troll
