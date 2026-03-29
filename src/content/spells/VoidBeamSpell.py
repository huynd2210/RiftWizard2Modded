from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class VoidBeamSpell(Spell):

	def on_init(self):
		self.range = 15
		self.max_charges = 6
		self.name = "Void Beam"
		self.requires_los = False
		self.damage = 25
		
		self.tags = [Tags.Arcane, Tags.Sorcery]
		self.level = 4

		self.element = Tags.Arcane

		self.upgrades['voidbomber'] = (1, 2, "Void Binding", "Slain enemies are raised as void bombers")
		self.upgrades['starbeam'] = (1, 3, "Star Beam", "Void beam also deals [fire] damage")
		self.upgrades['voidcurse'] = (1, 3, "Voidcurse", "Units in the aoe lose 25 [arcane] resist")
		# More void beam.... fork?  Combustion... but bigger?  Triple beam?

	def aoe(self, x, y):
		start = Point(self.caster.x, self.caster.y)
		target = Point(x, y)
		path = Bolt(self.caster.level, start, target, two_pass=False, find_clear=False)
		for point in path:
			yield point

	def cast(self, x, y):
		for point in self.aoe(x, y):
			
			# Kill walls
			if not self.caster.level.tiles[point.x][point.y].can_see:
				self.caster.level.make_floor(point.x, point.y)
			
			cur_tile = self.caster.level.tiles[point.x][point.y]

			# Kill clouds
			if cur_tile.cloud:
				cur_tile.cloud.kill()

			# Deal damage
			unit = self.caster.level.get_unit_at(point.x, point.y)
			if unit and are_hostile(self.caster, unit) and self.get_stat('voidcurse'):
				unit.apply_buff(VoidBeamResistDebuff())

			self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), self.element, self)
			if self.get_stat('starbeam'):
				self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Fire, self)

			if unit and not unit.is_alive() and self.get_stat('voidbomber'):
				bomber = VoidBomber()
				apply_minion_bonuses(self, bomber)
				self.summon(bomber, target = unit)
		yield

	def get_impacted_tiles(self, x, y):
		return list(self.aoe(x, y))

	def get_description(self):
		return "Deal [{damage}_arcane:arcane] damage and destroy walls in a beam.".format(**self.fmt_dict())

from .VoidBeamResistDebuff import VoidBeamResistDebuff

