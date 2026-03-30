from Level import *

from CommonContent import *

import random




def YoungBloodWitch():

	unit = Unit()
	unit.name = "Blood Witch"
	unit.max_hp = 13
	unit.flying = True

	ghosty = SimpleSummon(Bloodghast, num_summons=1, duration=10, cool_down=5)

	lifedrain = SimpleRangedAttack(damage=3, range=5, damage_type=Tags.Dark)

	lifedrain.onhit = lambda caster, target: drain_frenzy(caster, lifedrain, 1)
	lifedrain.name = "Life Drain Frenzy"
	lifedrain.description = "Drains life.\nGains 1 damage for 10 turns on hit."

	unit.spells.append(ghosty)
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Living, Tags.Dark]
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Holy] = -50
	return unit


from .Bloodghast import Bloodghast
from .Witch import Witch
