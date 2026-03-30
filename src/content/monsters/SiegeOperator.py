from Level import *

from CommonContent import *

import random




def SiegeOperator(siegespawn):
	unit = Unit()
	example_siege = siegespawn()
	for s in example_siege.spells:
		s.siege = True
		
	unit.spells = [OperateSiege(example_siege.name),
				   RepairSiege(example_siege.name),
				   Approach(example_siege.name),
				   BeginConstructingSiege(siegespawn)]
	return unit


from .Approach import Approach
from .BeginConstructingSiege import BeginConstructingSiege
from .OperateSiege import OperateSiege
from .RepairSiege import RepairSiege
