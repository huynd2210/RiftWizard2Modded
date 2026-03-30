from Level import *

from CommonContent import *

import random




def GreyMushboom():

	unit = Unit()
	unit.name = "Grey Mushboom"

	unit.asset_name = "mushboom_grey"

	unit.max_hp = 11

	def spores(caster, target):
		target.apply_buff(Stun(), 2)

	spores = SimpleRangedAttack(damage=1, damage_type=Tags.Poison, range=2, onhit=spores)
	spores.cool_down = 5
	spores.name = "Spore Puff"
	spores.description = "Applies 2 turns of stun"
	unit.spells.append(spores)
	
	unit.buffs.append(MushboomBuff(Stun, 3))

	unit.resists[Tags.Fire] = -50
	unit.resists[Tags.Ice] = -50
	unit.resists[Tags.Poison] = 100
	unit.tags = [Tags.Nature]

	return unit


from .MushboomBuff import MushboomBuff
