from Level import *

from CommonContent import *

import random




def BrainSapling():
	unit = Unit()
	unit.name = "Brain Sprouts"
	unit.asset_name = "brain_tree_saplings"
	unit.max_hp = 12

	unit.resists[Tags.Arcane] = 100
	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100
	unit.resists[Tags.Ice] = -50

	unit.tags = [Tags.Arcane, Tags.Nature]


	unit.spells.append(SimpleMeleeAttack(1, damage_type=Tags.Arcane))
	unit.buffs.append(ChanceToBecome(BrainBush, .02, name="Brain Bush"))

	unit.stationary = True
	return unit


from .BrainBush import BrainBush
