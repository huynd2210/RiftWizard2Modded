from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Blazerip(Spell):

	def on_init(self):
		self.name = "Blazerip"
		self.tags = [Tags.Arcane, Tags.Fire, Tags.Sorcery]
		self.level = 3
		self.max_charges = 8
		self.damage = 12
		self.range = 6
		self.requires_los = False
		self.radius = 3

		self.upgrades['mirror'] = (1, 3, "Dual Blazerip", "Blazerip also affects a symmetric area behind the player.")
		self.upgrades['aether_poison'] = (1, 3, "Aether Poison", "Inflicts Aether Poison on units it hits. Aether Poison lasts [4:duration] turns, and deals [1_arcane:damage] damage per turn, and causes the enemy to lose 50 [arcane] resistance during the duration.")
		self.upgrades['blazebugs'] = (1, 5, "Blazebugs", "On kill, summon a swarm of either Fae Flies or Burning Flies.")

	def get_fae_flies(self):
		flies = FlyCloud()
		BossSpawns.apply_modifier(BossSpawns.Faetouched, flies)
		return flies

	def get_fire_flies(self):
		flies = FlyCloud()
		BossSpawns.apply_modifier(BossSpawns.Flametouched, flies)
		return flies

	def summon_flies(self, x, y):
		flies = None
		if random.random() > .5:
			flies = self.get_fae_flies()
		else:
			flies = self.get_fire_flies()
		self.summon(flies, target=Point(x, y))
		yield

	def cast(self, x, y):
		points = self.get_impacted_tiles(x, y)
		for p in points:
			unit = self.caster.level.get_unit_at(p.x, p.y)
			if unit:
				if self.get_stat('aether_poison'):
					unit.apply_buff(AetherSicknessBuff(), self.get_stat('duration', base=4)) #currently applies debuff BEFORE dealing damage. Let me know if you want this to change to after.
			
			self.owner.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Arcane, self)
			
			if self.get_stat('blazebugs') and unit and not unit.is_alive():
				self.caster.level.queue_spell(self.summon_flies(p.x, p.y))
			
			if self.owner.level.tiles[p.x][p.y].is_wall():
				self.owner.level.make_floor(p.x, p.y)
			yield

		for p in reversed(points):
			unit = self.caster.level.get_unit_at(p.x, p.y)
			self.owner.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Fire, self)
			if self.get_stat('blazebugs') and unit and not unit.is_alive():
				self.caster.level.queue_spell(self.summon_flies(p.x, p.y))
			yield
	
	def fmt_dict(self):
		d = Spell.fmt_dict(self)
		d['width'] = 1 + 2*d['radius']
		return d

	def get_extra_examine_tooltips(self):
		return [self.spell_upgrades[0], self.spell_upgrades[1], self.spell_upgrades[2], self.get_fae_flies(), self.get_fire_flies()]

	def get_description(self):
		return ("Deals [{damage}_arcane:arcane] and [{damage}_fire:fire] damage in a [{width}_tile:radius] line perpendicular to the caster.\n"
				"Melts walls in the affected area.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y): 
		points = self.caster.level.get_perpendicular_line(self.caster, Point(x, y), length=self.get_stat('radius'))
		if self.get_stat('mirror'):
			mirrored_points = self.caster.level.get_perpendicular_line(self.caster, Point(2*self.caster.x-x, 2*self.caster.y-y), length=self.get_stat('radius'))
			for p in mirrored_points:
				points.append(p)
		return points

from .AetherSicknessBuff import AetherSicknessBuff

