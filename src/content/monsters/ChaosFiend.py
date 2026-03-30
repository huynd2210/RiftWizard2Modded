from Level import *

from CommonContent import *

import random




def ChaosFiend():
	unit = Unit()

	unit.name = "Chaos Fiend"
	unit.asset_name = "fiend_chaos"

	unit.max_hp = 166

	chaosball = SimpleRangedAttack(damage=13, range=6, radius=3, damage_type=[Tags.Fire, Tags.Lightning, Tags.Physical])
	chaosball.name = "Chaos Ball"

	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2

	summon_imps = SimpleSummon(spawn_func=ChaosImp, num_summons=3, cool_down=7)

	unit.spells = [summon_imps, chaosball, deathgaze]

	unit.tags = [Tags.Fire, Tags.Lightning, Tags.Demon]
	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Lightning] = 100
	unit.resists[Tags.Ice] = -50

	return unit


from .ChaosImp import ChaosImp
