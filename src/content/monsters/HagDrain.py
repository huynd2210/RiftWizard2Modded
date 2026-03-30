from Level import *

from CommonContent import *

import random


class HagDrain(Spell):

	def on_init(self):
		self.name = "Life Siphon"
		self.description = "Steal health from all living creatures in line of sight"
		self.damage = 2
		self.range = 0
		self.damage_type = Tags.Dark

	def can_cast(self, x, y):
		if self.caster.cur_hp >= self.caster.max_hp:
			return False
		if not any(Tags.Living in u.tags and u != self.caster for u in self.caster.level.get_units_in_los(self.caster)):
			return False
		return Spell.can_cast(self, x, y)

	def get_impacted_tiles(self, x, y):
		return self.caster.level.get_tiles_in_los(self.caster)

	def can_threaten(self, x, y):
		return self.owner.level.can_see(self.owner.x, self.owner.y, x, y)

	def bolt(self, target):
		damage = target.deal_damage(self.get_stat('damage'), Tags.Dark, self)
		yield
		for p in self.caster.level.get_points_in_line(target, self.caster, find_clear=True)[1:-1]:
			self.caster.level.show_effect(p.x, p.y, Tags.Dark, minor=True)
			yield
		if damage:
			self.owner.deal_damage(-damage, Tags.Heal, self)

	def cast_instant(self, x, y):
		total = 0
		for u in self.caster.level.get_units_in_los(self.caster):
			if u == self.caster:
				continue
			if Tags.Living not in u.tags:
				continue

			self.owner.level.queue_spell(self.bolt(u))
