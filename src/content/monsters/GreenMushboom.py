from Level import *

from CommonContent import *

import random




def GreenMushboom():

	unit = Unit()
	unit.name = "Green Mushboom"

	unit.asset_name = "mushboom_green"

	unit.max_hp = 11

	def spores(caster, target):
		target.apply_buff(Poison(), 4)

	spores = SimpleRangedAttack(damage=1, damage_type=Tags.Poison, range=2, onhit=spores)
	spores.cool_down = 3
	spores.name = "Poison Puff"
	spores.description = "Applies 4 turns of poison"
	unit.spells.append(spores)
	
	unit.buffs.append(MushboomBuff(Poison, 12))

	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Poison] = 100
	unit.tags = [Tags.Nature]

	return unit


from .MushboomBuff import MushboomBuff
