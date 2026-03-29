from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class ToxinBurst(Spell):

	def on_init(self):

		self.name = "Toxin Burst"
		self.level = 2

		self.tags = [Tags.Sorcery, Tags.Nature, Tags.Dark]

		self.damage = 1
		self.radius = 4
		self.duration = 20
		self.requires_los = False
		self.range = 12

		self.damage_type = Tags.Poison

		self.max_charges = 10

		self.upgrades['chemical_remedy'] = (4, 1, "Herbal Remedy", "All allies in the radius are healed instead of damaged and poisoned.")
		self.upgrades['deal_dark'] = (1, 3, "Withertoxin", "Toxin Burst also deals [15_dark:dark] damage.")
		self.upgrades['summon_bomber'] = (1, 3, "Toxin Bomber", "Summons a Poison Bomber in the center of the burst that deals [15_poison:poison] damage.")

	def get_bomber(self):
		unit = PoisonBomber()
		unit.spells[0].range = self.radius
		unit.buffs[0].radius = self.radius

		unit.name = "Toxin Bomber"
		return unit

	def cast(self, x, y):
		points = list(self.caster.level.get_points_in_ball(x, y, self.get_stat('radius')))
		random.shuffle(points)
		for p in points:

			if self.get_stat('chemical_remedy'):
				unit = self.owner.level.get_unit_at(p.x, p.y)
				if unit and not are_hostile(self.caster, unit):
					unit.deal_damage(-self.get_stat('damage'), Tags.Heal, self)
					continue	

			self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Poison, self)
			if self.get_stat('deal_dark'):
				self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage', base=15), Tags.Dark, self)
			
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit:
				unit.apply_buff(Poison(), self.get_stat('duration'))

			if random.random() < .3:
				yield
		
		if self.get_stat('summon_bomber'):
			self.summon(self.get_bomber(), target=Point(x, y))

	def get_description(self):
		return ("Deal [{damage}_poison:poison] damage and inflict [poison] on all units in a [{radius}_tile:radius] radius for [{duration}_turns:duration].\n"
				+ text.poison_desc).format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.get_bomber()]


