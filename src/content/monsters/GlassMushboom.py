from Level import *

from CommonContent import *

import random




def GlassMushboom():
	unit = Unit()
	unit.name = "Glass Mushboom"
	unit.asset_name = "mushboom_glass"
	unit.max_hp = 11
	unit.shields = 2

	unit.resists[Tags.Poison] = 100

	unit.tags = [Tags.Nature, Tags.Glass, Tags.Construct, Tags.Arcane]
	
	def spores(caster, target):
		target.apply_buff(GlassPetrifyBuff(), 2)

	spores = SimpleRangedAttack(damage=1, damage_type=Tags.Physical, range=2, onhit=spores, effect=Tags.Glassification)
	spores.cool_down = 4
	spores.name = "Glass Gas"
	spores.description = "Applies 2 turns of glassification to living enemies"

	unit.spells.append(spores)

	unit.buffs.append(MushboomBuff(GlassPetrifyBuff, 3))
	return unit


from .MushboomBuff import MushboomBuff
