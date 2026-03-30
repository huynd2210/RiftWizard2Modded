from Level import *

from CommonContent import *

import random




def VoidToad():

	unit = Unit()
	unit.name = 'Void Toad'
	unit.sprite.char = 'T'
	unit.sprite.color = Tags.Fire.color
	
	unit.max_hp = 25
	unit.shields = 2

	unit.resists[Tags.Arcane] = 75
	unit.resists[Tags.Ice] = -50

	unit.spells.append(ToadHop())
	voidlick = SimpleRangedAttack(name="Void Lick", damage=7, range=6, damage_type=Tags.Arcane, beam=True, melt=True)
	voidlick.onhit = lambda caster, target: pull(target, caster, 1)
	voidlick.requires_los = False
	voidlick.description = "Pulls the target towards the caster.\nMelts walls."
	unit.spells.append(voidlick)

	unit.tags = [Tags.Living, Tags.Arcane, Tags.Nature]
	return unit


from .ToadHop import ToadHop
