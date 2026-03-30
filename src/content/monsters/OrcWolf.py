from Level import *

from CommonContent import *

import random




def OrcWolf():
	wolf = Wolf()
	wolf.max_hp += 3
	wolf.name = "Orc Wolf"
	return wolf


from .Orc import Orc
from .Wolf import Wolf
