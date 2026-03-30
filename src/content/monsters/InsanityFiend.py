from Level import *

from CommonContent import *

import random




def InsanityFiend():
	unit = Unit()

	unit.name = "Insanity Fiend"
	unit.asset_name = "fiend_insanity"

	unit.max_hp = 166

	summon_imps = SimpleSummon(InsanityImp, num_summons=3, cool_down=7)
	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2
	disrupt = lambda caster, target : randomly_teleport(caster, 3)
	bolt = SimpleRangedAttack(damage=3, range=7, onhit=disrupt, damage_type=Tags.Arcane)
	bolt.name = "Phase Bolt"
	unit.spells = [summon_imps, deathgaze, bolt]

	unit.resists[Tags.Arcane] = 100

	unit.tags = [Tags.Arcane, Tags.Demon]
	return unit


from .InsanityImp import InsanityImp
