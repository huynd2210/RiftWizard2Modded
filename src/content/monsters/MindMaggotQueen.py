from Level import *

from CommonContent import *

import random




def MindMaggotQueen():
	unit = Unit()
	unit.sprite.char = 'M'
	unit.sprite.color = Color(250, 220, 100)
	unit.name = "Mind Maggot Queen"
	unit.max_hp = 90

	melee = SimpleMeleeAttack(9, onhit=drain_spell_charges)
	melee.name = "Brain Bite"
	melee.description = "On hit, drains a charge of a random spell"
	unit.spells.append(melee)

	unit.buffs.append(GeneratorBuff(spawn_func=MindMaggot, spawn_chance=.1))

	unit.tags = [Tags.Living, Tags.Arcane]
	return unit


from .GeneratorBuff import GeneratorBuff
from .MindMaggot import MindMaggot
