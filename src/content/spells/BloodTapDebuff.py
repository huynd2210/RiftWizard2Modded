from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class BloodTapDebuff(Buff):

	def __init__(self, spell):
		self.spell = spell
		Buff.__init__(self)

	def on_init(self):
		self.buff_type = BUFF_TYPE_CURSE
		self.name = "Lifedrain"
		self.color = Tags.Blood.color
		self.asset = ["status", "blood_tap"]

	def on_advance(self):
		for p in self.owner.level.get_points_in_line(self.owner, self.spell.caster)[1:-1]:
			self.owner.level.show_effect(p.x, p.y, Tags.Blood, minor=True)
		
		dmg = self.owner.deal_damage(self.spell.get_stat('damage'), Tags.Dark, self.spell)
		if dmg:
			self.spell.caster.deal_damage(-dmg, Tags.Heal, self.spell)

			# Blood bond healing
			if self.spell.get_stat('bond'):
				potential_targets = [u for u in self.owner.level.units if Tags.Living in u.tags and not are_hostile(self.spell.caster, u)]
				random.shuffle(potential_targets)
				for u in potential_targets[:self.spell.get_stat('num_targets', base=2)]:
					u.deal_damage(-dmg, Tags.Heal, self.spell)

		# Chain targets
		if self.spell.get_stat('chain'):
			potential_targets = self.owner.level.get_units_in_ball(self.owner, self.spell.get_stat('radius', base=3))
			potential_targets = [t for t in potential_targets if are_hostile(self.spell.caster, t) and t != self.owner]
			random.shuffle(potential_targets)

			for u in potential_targets[:self.spell.get_stat('num_targets', base=2)]:
				for p in self.owner.level.get_points_in_line(self.owner, u)[1:-1]:
					self.owner.level.show_effect(p.x, p.y, Tags.Blood, minor=True)

				dmg = u.deal_damage(self.spell.get_stat('damage'), Tags.Dark, self)
				if dmg:
					self.spell.caster.deal_damage(-dmg, Tags.Heal, self.spell)


