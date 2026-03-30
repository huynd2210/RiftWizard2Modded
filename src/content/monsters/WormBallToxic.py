from Level import *

from CommonContent import *

import random


def WormBallToxic(HP=10):
	unit = Unit()
	unit.max_hp = HP

	if HP >= 50:
		unit.name = "Massive Toxic Worm Ball"
		unit.asset_name = "wormball_large_toxic"

		def summon_worms(caster, target):
			worms = WormBallToxic(5)
			caster.level.summon(caster, worms, target)

		spitworms = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Physical, onhit=summon_worms, cool_down=3)
		unit.spells.append(spitworms)

	elif HP >= 10:
		unit.name = "Large Toxic Worm Ball"
		unit.asset_name = "wormball_med_toxic"
	else:
		unit.name = "Small Toxic Worm Ball"
		unit.asset_name = "wormball_small_toxic"

	if HP >= 10:
		unit.buffs.append(SplittingBuff(spawner=lambda : WormBallToxic(unit.max_hp // 2), children=2))

	unit.buffs.append(RegenBuff(3))
	unit.spells.append(SimpleMeleeAttack(HP // 2))
	unit.buffs.append(DamageAuraBuff(damage=2 if HP >= 10 else 1, damage_type=Tags.Poison, radius=3))

	unit.tags = [Tags.Living, Tags.Poison]
	unit.resists[Tags.Poison] = 100
	return unit
