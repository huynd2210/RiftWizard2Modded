from Level import *

from CommonContent import *

import random




def GreaterVampire():

	unit = Unit()

	unit.name = "Greater Vampire"

	unit.sprite.char = 'V'
	unit.sprite.color = Color(185, 72, 214)

	unit.resists[Tags.Fire] = -100

	unit.max_hp = 48
	unit.flying = True

	def drain(self, target):
		self.max_hp += 7
		self.cur_hp += 7
		drain_max_hp(target, 7)

	melee = SimpleMeleeAttack(damage=7, damage_type=Tags.Dark, onhit=drain)
	melee.name = "Greater Life Drain"
	melee.description = "Drains max hp"
	unit.spells.append(melee)

	unit.buffs.append(RespawnAs(VampireMist))

	unit.tags = [Tags.Undead, Tags.Dark]

	return unit


from .Vampire import Vampire
from .VampireMist import VampireMist
