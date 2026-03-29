from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonIcePhoenix(Spell):

	def on_init(self):
		self.name = "Ice Phoenix"
		self.level = 5
		self.max_charges = 3
		self.tags = [Tags.Conjuration, Tags.Ice, Tags.Holy]

		self.minion_health = 74
		self.minion_damage = 9
		self.minion_range = 4
		self.lives = 1

		self.radius = 6

		self.upgrades['lives'] = (2, 3, "Reincarnations", "The phoenix will reincarnate 2 more times")
		self.upgrades['ice_aura'] = (1, 4, "Ice Aura", "The phoenix gains 2 damage ice aura with a 6 tile radius")
		self.upgrades['heal_aura'] = (1, 3, "Heal Aura", "The phoenix gains a 1 hp regen aura with a 6 tile radius")

		self.must_target_empty = True

	def get_description(self):
		return ("Summon an ice phoenix.\n"
				"The phoenix has [{minion_health}_HP:minion_health], flies, and reincarnates once upon death.\n"
				"The phoenix has a ranged attack which deals [{minion_damage}_ice:ice] damage with a [{minion_range}_tile:minion_range] range.\n"
				"When the phoenix dies, it explodes in a [{radius}_tile:radius] burst, freezing enemies for 4 turns and dealing them [25_ice:ice] damage, and granting [2_SH:shields] to allies."
			).format(**self.fmt_dict())

	def make_phoenix(self):
		phoenix = Unit()
		phoenix.max_hp = self.get_stat('minion_health')
		phoenix.name = "Ice Phoenix"

		phoenix.tags = [Tags.Ice, Tags.Holy]

		phoenix.sprite.char = 'P'
		phoenix.sprite.color = Tags.Ice.color

		phoenix.buffs.append(IcePhoenixBuff(self.get_stat('radius')))
		phoenix.buffs.append(ReincarnationBuff(self.get_stat('lives')))

		if self.get_stat('ice_aura'):
			phoenix.buffs.append(DamageAuraBuff(damage=2, damage_type=Tags.Ice, radius=self.get_stat('radius')))
		if self.get_stat('heal_aura'):
			phoenix.buffs.append(HealAuraBuff(heal=1, radius=self.get_stat('radius')))

		phoenix.flying = True

		phoenix.resists[Tags.Ice] = 100
		phoenix.resists[Tags.Dark] = -50

		phoenix.spells.append(SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Ice))
		return phoenix

	def cast_instant(self, x, y):
		phoenix = self.make_phoenix()
		self.summon(phoenix, target=Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.make_phoenix()] + self.spell_upgrades

from .IcePhoenixBuff import IcePhoenixBuff

