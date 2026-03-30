from Level import *

from CommonContent import *

import random




def MindMaggot():
	unit = Unit()
	unit.sprite.char = 'm'
	unit.sprite.color = Color(250, 220, 100)
	unit.name = "Mind Maggot"
	unit.max_hp = 5

	melee = SimpleMeleeAttack(3, damage_type=Tags.Arcane, onhit=drain_spell_charges)
	melee.description = "On hit, drains a charge of a random spell"
	melee.name = "Brain Bite"
	unit.spells.append(melee)

	unit.buffs.append(MindMaggotBuff())

	unit.tags = [Tags.Living, Tags.Arcane]
	return unit


from .MindMaggotBuff import MindMaggotBuff
