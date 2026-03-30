from Level import *

from CommonContent import *

import random




def IronFiend():
	unit = Unit()
	unit.sprite.char = 'P'
	unit.sprite.color = Tags.Construct.color
	unit.name = "Iron Fiend"

	unit.asset_name = 'iron_demon'

	unit.max_hp = 166

	ironshot = SimpleRangedAttack(damage=7, range=16, effect=Tags.Petrification)
	ironshot.name = "Iron Gaze"
	ironshot.description = "Petrifies target for 1 turn"
	ironshot.onhit = lambda caster, target: target.apply_buff(PetrifyBuff(), 1)
	ironshot.cool_down = 5

	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.name = "Death Beam"
	deathgaze.cool_down = 2
	summon_imps = SimpleSummon(spawn_func=IronImp, num_summons=3, cool_down=7)

	unit.spells.append(ironshot)
	unit.spells.append(deathgaze)
	unit.spells.append(summon_imps)

	unit.tags = [Tags.Metallic, Tags.Demon]

	return unit


from .IronImp import IronImp
