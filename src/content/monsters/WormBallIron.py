from Level import *

from CommonContent import *

import random


def WormBallIron(HP=10):
	unit = Unit()
	unit.max_hp = HP

	if HP >= 50:
		unit.name = "Massive Iron Worm Ball"
		unit.asset_name = "wormball_large_iron"

		def summon_worms(caster, target):
			worms = WormBallIron(5)
			caster.level.summon(caster, worms, target)

		spitworms = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Physical, onhit=summon_worms, cool_down=3)
		unit.spells.append(spitworms)

	elif HP >= 10:
		unit.name = "Large Iron Worm Ball"
		unit.asset_name = "wormball_med_iron"
	else:
		unit.name = "Small Iron Worm Ball"
		unit.asset_name = "wormball_small_iron"

	if HP >= 10:
		unit.buffs.append(SplittingBuff(spawner=lambda : WormBallIron(unit.max_hp // 2), children=2))

	unit.buffs.append(RegenBuff(3))
	unit.spells.append(SimpleMeleeAttack(3 + HP // 2))

	unit.tags = [Tags.Construct, Tags.Metallic]
	return unit
