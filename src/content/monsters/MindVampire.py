from Level import *

from CommonContent import *

import random




def MindVampire():

	unit = Unit()

	unit.name = "Mind Vampire"

	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Fire] = -100

	unit.max_hp = 25
	unit.shields = 3
	unit.flying = True

	def mind_drain(self, target):
		if self.shields < 3:
			self.add_shields(1)
		drain_spell_charges(self, target)
	
	melee = SimpleMeleeAttack(damage=7, damage_type=Tags.Arcane, onhit=mind_drain)
	melee.name = "Mind Drain"
	melee.description = "Drains spell charges from the target and adds 1 shield to the caster, to a max of 3."

	unit.spells.append(melee)

	unit.buffs.append(RespawnAs(VampireEye))

	unit.tags = [Tags.Arcane, Tags.Dark, Tags.Undead]

	return unit


from .Vampire import Vampire
from .VampireEye import VampireEye
