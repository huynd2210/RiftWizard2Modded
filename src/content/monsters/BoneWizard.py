from Level import *

from CommonContent import *

import random




def BoneWizard():
	unit = Unit()
	unit.name = "Bone Wizard"
	unit.max_hp = 54
	unit.shields = 1

	swap = WizardSwap(Tags.Undead)
	swap.name = "Bone Swap"
	swap.cool_down = 10

	bones = SimpleSummon(RandomShambler, num_summons=13, cool_down=33, global_summon=True)
	bones.name = "Raise Bones"

	knights = SimpleSummon(BoneKnight, num_summons=1, cool_down=24)
	knights.name = "Assemble Bone Knight"

	def make_skeleton(caster, target):
		raise_skeleton(caster, target)
		yield

	def try_raise(caster, target):
		if not target.is_alive():
			caster.level.queue_spell(make_skeleton(caster, target))

	dbolt = SimpleRangedAttack(damage=7, range=6, damage_type=Tags.Dark, onhit=try_raise)
	dbolt.name = "Death Bolt"
	dbolt.description = "Raises slain targets as skeletons"

	unit.spells = [bones, knights, swap, dbolt]

	unit.resists[Tags.Dark] = 100
	unit.resists[Tags.Arcane] = 50
	unit.resists[Tags.Physical] = 50

	unit.tags = [Tags.Dark, Tags.Undead]

	return unit


from .BoneKnight import BoneKnight
from .RandomShambler import RandomShambler
from .WizardSwap import WizardSwap
