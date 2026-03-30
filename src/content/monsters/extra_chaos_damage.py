from Level import *

from CommonContent import *

import random


def extra_chaos_damage(caster, target, spell):
	dtype = random.choice([Tags.Physical, Tags.Fire, Tags.Lightning])
	damage = 5
	target.deal_damage(damage, dtype, spell)
