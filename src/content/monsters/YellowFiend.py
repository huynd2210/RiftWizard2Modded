from Level import *

from CommonContent import *

import random




def YellowFiend():
	unit = Unit()
	unit.sprite.char = 'P'
	unit.sprite.color = Tags.Lightning.color
	unit.name = "Storm Fiend"

	unit.asset_name = 'spark_demon'

	unit.max_hp = 166

	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2
	summon_imps = SimpleSummon(spawn_func=SparkImp, num_summons=3, cool_down=7)

	unit.spells.append(FiendStormBolt())
	unit.spells.append(deathgaze)
	unit.spells.append(summon_imps)

	unit.tags = [Tags.Lightning, Tags.Demon]

	unit.resists[Tags.Lightning] = 100

	return unit


from .FiendStormBolt import FiendStormBolt
from .SparkImp import SparkImp
