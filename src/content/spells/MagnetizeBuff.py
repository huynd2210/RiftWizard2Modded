from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MagnetizeBuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.name = "Magnetized"
		self.asset = ['status', 'magnetized']

	def on_applied(self, owner):
		self.buff_type = BUFF_TYPE_CURSE if are_hostile(self.owner, self.spell.owner) else BUFF_TYPE_BLESS

	def on_advance(self):
		# pull stuff towards self
		units = [u for u in self.owner.level.get_units_in_ball(self.owner, self.spell.get_stat('radius')) if u != self.owner]
		random.shuffle(units)
		units.sort(key=lambda u: distance(u, self.owner))
		for u in units:
			# Only hit targets hostile to the caster
			if not are_hostile(u, self.spell.owner):
				continue
			for p in self.owner.level.get_points_in_line(self.owner, u):
				self.owner.level.show_effect(p.x, p.y, Tags.Lightning, minor=True)

			pull(u, self.owner, self.spell.get_stat('pull_strength'))

			if distance(self.owner, u) < 2:
				u.apply_buff(Stun(), 1)
				if self.spell.get_stat('cast_mercurize'):
					mercurize_buff = MercurizeBuff(self.spell.caster.get_or_make_spell(MercurizeSpell))
					u.apply_buff(mercurize_buff, self.spell.get_stat('duration', base=1)) #change to 2? since buffs act weird w/ 1 duration
				u.deal_damage(self.spell.get_stat('damage'), Tags.Lightning, self)
			elif self.spell.get_stat('electromagnetism'):
				u.deal_damage(self.spell.get_stat('damage'), Tags.Lightning, self)

from .MercurizeBuff import MercurizeBuff
from .MercurizeSpell import MercurizeSpell

