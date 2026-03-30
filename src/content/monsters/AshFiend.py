from Level import *

from CommonContent import *

import random




def AshFiend():
	unit = Unit()
	unit.name = "Ash Fiend"
	unit.asset_name = "fiend_ash"

	unit.max_hp = 166
	
	summon_imps = SimpleSummon(AshImp, num_summons=3, cool_down=7)
	
	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2

	ashblast = SimpleRangedAttack(damage=7, range=6, radius=3, damage_type=[Tags.Fire, Tags.Dark, Tags.Poison], buff=BlindBuff, buff_duration=1)
	ashblast.cool_down = 2
	ashblast.name = "Ash Blast"	
	
	unit.spells = [summon_imps, ashblast, deathgaze]
	unit.tags = [Tags.Fire, Tags.Demon]
	unit.resists[Tags.Fire] = 100

	return unit


from .AshImp import AshImp
