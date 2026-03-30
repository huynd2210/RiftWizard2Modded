from Level import *

from CommonContent import *

import random


def WormBallGhostly(HP=10):
	unit = Unit()
	unit.max_hp = HP

	if HP >= 50:
		unit.name = "Massive Ghostly Worm Ball"
		unit.asset_name = "wormball_large_ghostly"

		def summon_worms(caster, target):
			worms = WormBallGhostly(5)
			caster.level.summon(caster, worms, target)

		spitworms = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Physical, onhit=summon_worms, cool_down=3)
		unit.spells.append(spitworms)
		
	elif HP >= 10:
		unit.name = "Large Ghostly Worm Ball"
		unit.asset_name = "wormball_med_ghostly"
	else:
		unit.name = "Small Ghostly Worm Ball"
		unit.asset_name = "wormball_small_ghostly"

	if HP >= 10:
		unit.buffs.append(SplittingBuff(spawner=lambda : WormBallGhostly(unit.max_hp // 2), children=2))

	unit.buffs.append(RegenBuff(3))
	unit.spells.append(SimpleMeleeAttack(HP // 2, damage_type=Tags.Dark))

	unit.resists[Tags.Physical] = 100
	unit.tags = [Tags.Undead]
	return unit
