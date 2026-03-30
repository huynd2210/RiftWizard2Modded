from Level import *

from CommonContent import *

import random




def OldBloodWitch():
	unit = Unit()
	unit.name = "Old Blood Witch"

	unit.max_hp = 24

	ghosty = SimpleSummon(Bloodghast, num_summons=2, duration=10, cool_down=5)

	lifedrain = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Dark)

	lifedrain.onhit = lambda caster, target: drain_frenzy(caster, lifedrain, 2)
	lifedrain.name = "Life Drain Frenzy"
	lifedrain.description = "Drains life.\nGains 2 damage for 10 turns on hit."

	unit.spells.append(ghosty)
	unit.spells.append(lifedrain)

	unit.tags = [Tags.Living, Tags.Dark]
	unit.resists[Tags.Dark] = 50
	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Holy] = -50
	return unit


from .Bloodghast import Bloodghast
from .Witch import Witch
