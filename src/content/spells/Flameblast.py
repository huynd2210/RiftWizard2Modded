from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class Flameblast(Spell):

	def on_init(self):
		self.name = "Fan of Flames"
		self.tags = [Tags.Sorcery, Tags.Fire]
		self.max_charges = 18
		self.damage = 9
		self.element = Tags.Fire
		self.range = 5
		self.angle = math.pi / 6.0
		self.level = 2
		self.can_target_self = False
		self.melt_walls = 0
		self.max_channel = 10

		self.upgrades['heal'] = (1, 3, "Healing Hearthfire", "Fan of Flames heals allies instead of damaging them.")
		self.upgrades['frostfire'] = (1, 4, "Fan of Frostfire", "Fan of flames also deals Ice damage.")
		self.upgrades['wildfire'] = (1, 5, "Wildfire", "Fan of Flames gains 1 range for the next turn for each enemy unit killed.")
		#self.upgrades['channel'] = (1, 2, "Channeling", "Fan of Flames can be channeled for up to 10 turns")
		self.channel = 1

	def get_description(self):
		return ("Deal [{damage}_fire:fire] damage to all units in a cone.\n"
				"This spell can be channeled for up to [{max_channel}_turns:duration].  The effect is repeated each turn the spell is channeled.").format(**self.fmt_dict())
 
	def aoe(self, x, y):
		origin = get_cast_point(self.caster.x, self.caster.y, x, y)
		target = Point(x, y)
		return Burst(self.caster.level, 
				     Point(self.caster.x, self.caster.y), 
				     self.get_stat('range'), 
				     burst_cone_params=BurstConeParams(target, self.angle), 
				     ignore_walls=self.get_stat('melt_walls'))
		
	def cast(self, x, y, channel_cast=False):

		if self.get_stat('channel') and not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y)), self.get_stat('max_channel'))
			return

		for stage in self.aoe(x, y):
			for point in stage:
				if self.get_stat('melt_walls') and self.caster.level.tiles[point.x][point.y].is_wall():
					self.caster.level.make_floor(point.x, point.y)
				if point.x == self.caster.x and point.y == self.caster.y:
					continue
				unit = self.caster.level.get_unit_at(point.x, point.y)
				if unit:
					if are_hostile(unit, self.caster) or not self.get_stat('heal'): #Always deal damage if FoF does not heal. If FoF heals, only deal damage to hostile enemies.
						self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), self.element, self)
						if self.get_stat('frostfire'):
							self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Ice, self)
					else:
						self.caster.level.deal_damage(point.x, point.y, -self.get_stat('damage'), Tags.Heal, self)
					
					if not unit.is_alive() and self.get_stat('wildfire'):
						self.caster.apply_buff(WildfireCharge(), 2)
				else:
					self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), self.element, self)
					if self.get_stat('frostfire'):
						self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Ice, self)
			yield

	def get_impacted_tiles(self, x, y):
		return [p for stage in self.aoe(x, y) for p in stage]

from .WildfireCharge import WildfireCharge

