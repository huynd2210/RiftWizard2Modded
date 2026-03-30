from Level import *

from CommonContent import *

import random




def GlassGolem():
	golem = Golem()
	golem.name = "Glass Golem"
	golem.shields = 2
	golem.tags.append(Tags.Glass)
	golem.resists[Tags.Physical] = -100
	return golem


from .Golem import Golem
