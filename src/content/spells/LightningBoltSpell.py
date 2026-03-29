from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class LightningBoltSpell(Spell):
 
	def on_init(self):
		self.damage = 12
		self.range = 11
		self.name = "Lightning Bolt"
		self.max_charges = 18
		self.element = Tags.Lightning

		self.tags = [Tags.Lightning, Tags.Sorcery]
		self.level = 1

		self.upgrades['channel'] = (1, 2, "Channeling", "Lightning bolt can be channeled for up to 10 turns.")
		self.upgrades['scrolls'] = (1, 7, "Electric Ink", "Whenever Lightning Bolt kills a unit, spawn a living lightning scroll that can cast your Lightning Bolt spell once.")
		self.upgrades['energy'] = (1, 5, "Energy Bolt", "Lightning bolt also deals arcane damage")

		self.suicide = False
		self.damage_type = Tags.Lightning # For scroll AI

		# Generally shoot from the caster but not always
		self.origin_point = None

	def get_description(self):
		return "Deals [{damage}_lightning:lightning] damage in a beam.".format(**self.fmt_dict())

	def scroll(self):
		scroll = LivingLightningScroll()
		scroll.spells = []
		apply_minion_bonuses(self, scroll)

		# Make sure that the parent is the original wizard, not the current living spell scroll
		spell_parent = self.statholder if self.statholder else self.caster

		spell = grant_minion_spell(LightningBoltSpell, scroll, spell_parent, 0)
		spell.suicide = True
		return scroll

	def _fire_bolt(self, start, target, dtype):
		for point in Bolt(self.caster.level, start, target):
			unit = self.owner.level.get_unit_at(*point)
			self.caster.level.deal_damage(point.x, point.y, self.get_stat('damage'), dtype, self)

			if unit and self.get_stat('scrolls') and not unit.is_alive():
				scroll = self.scroll()
				self.summon(scroll, target=unit)

		for i in range(4):
			yield

	def cast(self, x, y, channel_cast=False):

		if self.get_stat('channel') and not channel_cast:
			check_fn = self.should_ai_channel if not self.caster.is_player_controlled else None
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y), channel_check=check_fn), 10)
			return

		start = self.origin_point or self.caster
		target = Point(x, y)

		dtypes = [Tags.Lightning]

		if self.get_stat('chaos'):
			dtypes = [Tags.Lightning, Tags.Fire]
		if self.get_stat('energy'):
			dtypes = [Tags.Lightning, Tags.Arcane]

		for dtype in dtypes:
			yield from self._fire_bolt(start, target, dtype)

		# For scrolls
		if self.suicide:
			self.caster.kill()

	def get_impacted_tiles(self, x, y):
		start = Point(self.caster.x, self.caster.y)
		target = Point(x, y)
		return list(Bolt(self.caster.level, start, target))

	def should_ai_channel(self, target):
		tiles = self.get_impacted_tiles(target.x, target.y)
		units = [self.owner.level.get_unit_at(t.x, t.y) for t in tiles]
		units = [u for u in units if u]
		return any(are_hostile(self.caster, u) and u.resists[Tags.Lightning] < 100 for u in units)


