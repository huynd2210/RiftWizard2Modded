from Level import *

from CommonContent import *

import random




def FalseProphet():

	unit = Unit()
	unit.name = "False Prophet"

	unit.max_hp = 28

	unit.spells.append(FalseProphetHolyBlast())
	unit.buffs.append(ReincarnationBuff(1))

	unit.resists[Tags.Holy] = 100
	unit.resists[Tags.Fire] = 50

	unit.tags = [Tags.Living, Tags.Holy]
	return unit


from .FalseProphetHolyBlast import FalseProphetHolyBlast
