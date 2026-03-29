from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FlameStrikeSpell(Spell):

	def on_init(self):
		self.max_charges = 2
		self.radius = 1
		self.damage = 50
		self.element = Tags.Fire
		self.range = 10
		self.name = "Pillar of Fire"
		self.requires_los = False

		self.tags = [Tags.Fire, Tags.Holy, Tags.Sorcery]
		self.level = 5

		self.upgrades['channel'] = (1, 3, "Channeling", "Pillar of Flame becomes a channeled spell")
		self.upgrades['disruption'] = (1, 3, "Disrupting Flames", "Strips main target of shields and applies -50 Fire resist for [10:duration] turns.")
		self.upgrades['cast_annihilate'] = (1, 4, "Pillar of Annihilation", "On kill, casts your Annihilate spell on up to 4 enemy units in line of sight of the target tile.")

	def cast(self, x, y, channel_cast=False):
		
		if self.get_stat('channel') and not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y)))
			return

		target = Point(x, y)

		for stage in Burst(self.caster.level, target, self.get_stat('radius')):
			for point in stage:
				unit = self.caster.level.get_unit_at(point.x, point.y)
				damage = self.get_stat('damage')
				if point.x == x and point.y == y:
					damage = damage * 2
					if unit and self.get_stat('disruption'):
						unit.shields = 0
						unit.apply_buff(PillarDisruptionDebuff(), self.get_stat('duration', base=10))
				self.caster.level.deal_damage(point.x, point.y, damage, self.element, self)

				# process Pillar of Annihilation on kill procs
				if unit and self.get_stat('cast_annihilate') and not unit.is_alive():
					possible_targets = self.caster.level.get_units_in_los(point)
					possible_targets = [t for t in possible_targets if are_hostile(t, self.caster)]
					random.shuffle(possible_targets)
					
					annihilate = AnnihilateSpell()
					annihilate.origin_point = Point(unit.x, unit.y)
					annihilate.statholder = self.caster
					annihilate.caster = self.caster
					annihilate.owner = self.caster

					num_targets = self.get_stat('num_targets', base=4)

					for t in possible_targets[:num_targets]:
						self.owner.level.act_cast(self.caster, annihilate, t.x, t.y, pay_costs=False, instant=True)

				yield

 
	def get_impacted_tiles(self, x, y):
			return [p for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')) for p in stage]

	def get_description(self):
		return ("Deal [{damage}_fire:fire] in a [{radius}_tile:radius] burst.\n"
			    "Deal double damage to the center tile.").format(**self.fmt_dict())

from .AnnihilateSpell import AnnihilateSpell
from .PillarDisruptionDebuff import PillarDisruptionDebuff

