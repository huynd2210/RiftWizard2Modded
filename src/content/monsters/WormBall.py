from Level import *

from CommonContent import *

import random


def WormBall(HP=10):
	unit = Unit()
	unit.max_hp = HP

	if HP >= 50:
		unit.name = "Worm Shambler"
		unit.asset_name = "ball_of_worms_large"
	
		def summon_worms(caster, target):
			worms = WormBall(5)
			caster.level.summon(caster, worms, target)

		spitworms = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Physical, onhit=summon_worms, cool_down=3)
		spitworms.name = "Worm Bolt"
		spitworms.description = "Summons a tiny worm ball near the target"
		unit.spells.append(spitworms)
	elif HP >= 10:
		unit.name = "Large Worm Ball"
		unit.asset_name = "ball_of_worms_med"
	else:
		unit.name = "Small Worm Ball"
		unit.asset_name = "ball_of_worms_small"

	if HP >= 10:
		unit.buffs.append(SplittingBuff(spawner=lambda : WormBall(unit.max_hp // 2), children=2))

	unit.buffs.append(RegenBuff(3))
	unit.spells.append(SimpleMeleeAttack(HP // 2))

	unit.tags = [Tags.Living]
	return unit
