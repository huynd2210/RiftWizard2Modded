from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class LightningHaloSpell(Spell):

	def on_init(self):
		self.name = "Lightning Halo"
		self.range = 0
		self.max_charges = 5
		self.duration = 9
		self.tags = [Tags.Enchantment, Tags.Lightning]
		self.level = 3
		self.damage = 15
		self.element = Tags.Lightning

		self.radius = 3
		self.upgrades['ring_of_fire'] = (1, 3, "Ring of Fire", "Lightning Halo creates an additional ring with 1 greater radius that deals [fire:fire] damage.")
		self.upgrades['radioactivity'] = (1, 3, "Radioactive Field", "Deals 50% [poison:poison] damage to enemies inside the halo.") #made it 50% because dealing 100% damage to all units within radius is very powerful
		self.upgrades['expanding'] = (1, 3, "Lightning Nova", "Every turn, Lightning Halo gets +1 radius")
 
	def cast_instant(self, x, y):

		buff = LightningHaloBuff(self)
		buff.radius = self.get_stat('radius')
		self.caster.apply_buff(buff, self.get_stat('duration'))

	def get_impacted_tiles(self, x, y):
		points = self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, self.get_stat('radius'))
		if not self.get_stat('radioactivity'):
			points = [p for p in points if p != Point(self.caster.x, self.caster.y) and distance(self.caster, p) >= self.get_stat('radius') - 1]

		if self.get_stat('ring_of_fire'):
			points_fire = self.owner.level.get_points_in_ball(self.owner.x, self.owner.y, self.get_stat('radius') + 1)
			points_fire = [p for p in points_fire if p != Point(self.owner.x, self.owner.y) and distance(self.owner, p) >= self.get_stat('radius')]
			points += points_fire
		return points

	def get_description(self):
		return ("Deal [{damage}_lightning:lightning] damage to all units in a [{radius}_tile:radius] ring each turn.\n"
				"Lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .LightningHaloBuff import LightningHaloBuff

