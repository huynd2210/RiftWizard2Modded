from Level import *

from CommonContent import *

import random




def RandomShambler():

	hp = random.choice([
			random.randint(1, 4),
			random.randint(1, 16),
			random.randint(1, 26),
			random.randint(1, 50),
		])

	return BoneShambler(hp)


from .BoneShambler import BoneShambler
