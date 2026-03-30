from Level import *

from CommonContent import *

import random


def MindDevourer():

	unit = Unit()
	unit.name = "Mind Devourer"

	unit.shields = 2
	unit.max_hp = 42

	melee = SimpleMeleeAttack(8, damage_type=Tags.Arcane, onhit=drain_spell_charges)
	melee.name = "Brain Bite"
	melee.description = "On hit, drains a charge of a random spell"
	unit.spells.append(melee)

	pull = PullAttack(damage=3, range=6, color=Tags.Tongue.color)
	pull.name = "Tentacle"
	unit.spells.append(pull)

	unit.tags = [Tags.Arcane, Tags.Living]
	unit.resists[Tags.Arcane] = 100

	return unit
