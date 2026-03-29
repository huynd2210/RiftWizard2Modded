from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class EnergyCascadeBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)
		self.charge = 0

	def on_init(self):
		self.name = "Ion Tentacles"
		self.color = Tags.Arcane.color
		self.buff_type = BUFF_TYPE_BLESS
		self.stack_type = STACK_REPLACE

	def on_applied(self, owner):
		self.counter = self.turns_left // 2

	def on_advance(self):
		self.owner.level.queue_spell(self.do_effect())

	def get_description(self):
		return "%s" % self.counter

	def do_effect(self):
		# Hit only enemies?  Upgrade to only hit enemies maybe?
		enemies = [u for u in self.owner.level.units if are_hostile(u, self.owner)]
		random.shuffle(enemies)
		enemies.sort(key=lambda u: distance(u, self.owner))

		num_targets = self.spell.get_stat('num_targets', base=self.spell.num_targets + self.charge)
		for t in enemies[:num_targets]:
			damage = self.spell.get_stat('damage')
			dtype = random.choice([Tags.Arcane, Tags.Lightning])
			t.deal_damage(damage, dtype, self.spell)
			self.owner.level.show_path_effect(self.owner, t, dtype, minor=True)
			yield
		
		self.counter -= 1
		if self.counter > 0:
			self.charge += 1
		else:
			self.charge -= 1


