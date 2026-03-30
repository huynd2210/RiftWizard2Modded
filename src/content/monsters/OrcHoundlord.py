from Level import *

from CommonContent import *

import random




def OrcHoundlord():
	unit = Orc()
	unit.name = "Orc Houndlord"
	unit.max_hp += 9
	houndy = SimpleSummon(OrcWolf, num_summons=2, cool_down=10)
	unit.spells.insert(0, houndy)
	return unit


from .Orc import Orc
from .OrcWolf import OrcWolf
