from Level import *

from CommonContent import *

import random




def GlassCockatrice():
	cockatrice = Cockatrice()
	cockatrice.name = "Glass Cockatrice"
	cockatrice.tags.append(Tags.Glass)
	cockatrice.spells[1] = GlassyGaze()
	cockatrice.shields = 2
	return cockatrice


from .Cockatrice import Cockatrice
from .GlassyGaze import GlassyGaze
