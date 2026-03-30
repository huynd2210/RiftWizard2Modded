from Level import *

from CommonContent import *

import random




def FurnaceFiend():
	unit = Unit()

	unit.name = "Furnace Fiend"
	unit.asset_name = "fiend_furnace"

	unit.max_hp = 166

	summon_imps = SimpleSummon(FurnaceImp, num_summons=3, cool_down=7)
	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2
	
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Lightning] = 75

	fireblast = FireBreath()

	fireblast.range = 5
	fireblast.damage = 13
	fireblast.name = "Fire Blast"
	fireblast.cool_down = 0	

	unit.spells = [summon_imps, deathgaze, fireblast]

	unit.buffs.append(DamageAuraBuff(damage=2, damage_type=Tags.Fire, radius=7))
	unit.tags = [Tags.Fire, Tags.Metallic, Tags.Demon]

	return unit


from .FireBreath import FireBreath
from .FurnaceImp import FurnaceImp
