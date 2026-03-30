from Level import *

from CommonContent import *

import random




def RotFiend():
	unit = Unit()
	unit.name = "Rot Fiend"
	unit.asset_name = "fiend_rot"

	unit.max_hp = 166

	summon_imps = SimpleSummon(RotImp, num_summons=3, cool_down=7)
	deathgaze = SimpleRangedAttack(damage=5, range=16, beam=True, damage_type=Tags.Dark)
	deathgaze.cool_down = 2

	def rot(caster, target):
		drain_max_hp(target, 3)

	rotball = SimpleRangedAttack(damage=4, range=6, radius=2, damage_type=Tags.Dark, onhit=rot)
	rotball.description = "Targets permenantly lose 3 max hp."
	rotball.name = "Rot Blast"

	unit.spells = [summon_imps, deathgaze, rotball]

	unit.tags = [Tags.Dark, Tags.Demon]
	return unit


from .RotImp import RotImp
