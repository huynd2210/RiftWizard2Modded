from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SilverSpearSpell(Spell):

	def on_init(self):
		self.name = "Silver Spear"
		self.level = 3
		self.max_charges = 25
		self.tags = [Tags.Holy, Tags.Metallic, Tags.Sorcery]

		self.damage = 27

		self.range = 11
		self.radius = 1

		self.upgrades['deal_lightning'] = (1, 3, "Copper Shaft", "Deals Lightning damage to all enemies adjacent to the spear.")
		self.upgrades['cast_holyblast'] = (1, 4, "Consecration", "Cast your Heavenly Blast on slain targets.")
		#self.upgrades['barrage'] = (1, 4, "Spear Barrage", "Shoots 3 parallel spears.")

	def get_description(self):
		return ("Deals [{damage}_physical:physical] damage to the target.\n"
				"Deals [{damage}_holy:holy] damage to [dark] and [arcane] units within a [{radius}_tile:radius] away from the projectiles path.".format(**self.fmt_dict()))

	def get_impacted_tiles(self, x, y):
		spear_offsets = [Point(0, 0)]
		if self.get_stat('barrage'):
			pass
		points = set()
		for spear in spear_offsets:
			for p in self.caster.level.get_points_in_line(Point(self.caster.x + spear.x, self.caster.y + spear.y), Point(x + spear.x, y + spear.y))[1:]:
				for q in self.caster.level.get_points_in_ball(p.x, p.y, self.get_stat('radius')):
					if q not in points:
						yield q
						points.add(q)

	def cast(self, x, y):
		spear_offsets = [Point(0, 0)]
		#trigonometry fun for parallel spears
		if self.get_stat('barrage'):
			pass #couldn't get the trigonometry fun to work :(
		hits = set()
		# todo- holy sparkles randomly around projectile?
		for spear_offset in spear_offsets:
			
			start_x = self.caster.x + spear_offset.x
			start_y = self.caster.y + spear_offset.y

			start = Point(start_x, start_y)

			end = Point(0, 0)
			
			end_x = x + spear_offset.x
			end_y = y + spear_offset.y

			end = Point(end_x, end_y)

			for p in self.caster.level.get_points_in_line(start, end)[1:]:
				self.caster.level.projectile_effect(p.x, p.y, proj_name='silver_spear', proj_origin=start, proj_dest=end)
				units = self.owner.level.get_units_in_ball(p, self.get_stat('radius'))
				for unit in units:
					if unit in hits:
						continue
					hits.add(unit)
					if Tags.Arcane in unit.tags or Tags.Dark in unit.tags:
						unit.deal_damage(self.get_stat('damage'), Tags.Holy, self)
					if self.get_stat('deal_lightning') and unit != self.caster:
						unit.deal_damage(self.get_stat('damage'), Tags.Lightning, self)
					if self.get_stat('cast_holyblast') and not unit.is_alive():
						holy_blast_spell = self.caster.get_or_make_spell(HolyBlast)
						for _ in self.caster.level.act_cast(self.caster, holy_blast_spell, unit.x, unit.y, pay_costs=False, queue=False):
							yield
				yield

		unit = self.caster.level.get_unit_at(x, y)
		if unit:
			unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)
			if self.get_stat('cast_holyblast') and not unit.is_alive():
				holy_blast_spell = self.caster.get_or_make_spell(HolyBlast)
				for _ in self.caster.level.act_cast(self.caster, holy_blast_spell, unit.x, unit.y, queue=False, pay_costs=False):
					yield

from .HolyBlast import HolyBlast

