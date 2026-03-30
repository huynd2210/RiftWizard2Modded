from Level import *

from CommonContent import *

import random




def RedFiend():
	unit = Unit()
	unit.sprite.char = 'P'
	unit.sprite.color = Tags.Fire.color
	unit.name = "Fire Fiend"

	unit.asset_name = 'fire_demon'

	unit.max_hp = 166

	fireball = SimpleRangedAttack(damage=13, range=6, radius=2, damage_type=Tags.Fire)
	fireball.cool_down = 2

	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2
	summon_imps = SimpleSummon(spawn_func=FireImp, num_summons=3, cool_down=7)

	unit.spells.append(fireball)
	unit.spells.append(deathgaze)
	unit.spells.append(summon_imps)

	unit.resists[Tags.Fire] = 100
	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Ice] = -50

	unit.tags = [Tags.Fire, Tags.Demon]

	return unit


from .FireImp import FireImp
