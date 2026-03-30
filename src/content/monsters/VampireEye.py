from Level import *

from CommonContent import *

import random




def VampireEye():
	unit = Unit()
	unit.name = "Vampire Eye"
	unit.sprite.char = 'e'
	unit.sprite.color = Tags.Arcane.color
	unit.max_hp = 10
	unit.shields = 1
	unit.resists[Tags.Arcane] = 50
	unit.flying = True
	unit.is_coward = True

	drain = SimpleRangedAttack(damage=2, range=99, damage_type=Tags.Dark)
	drain.onhit = lambda caster, target: caster.deal_damage(-2, Tags.Heal, drain)
	drain.name = "Life Drain"
	drain.cool_down = 2
	drain.description = "Drains life"

	unit.spells.append(drain)

	unit.buffs.append(TeleportyBuff())

	unit.buffs.append(MatureInto(MindVampire, 20))

	unit.tags = [Tags.Arcane, Tags.Dark, Tags.Undead]
	return unit


from .MindVampire import MindVampire
from .Vampire import Vampire
