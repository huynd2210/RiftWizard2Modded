from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MeteorShower(Spell):

	def on_init(self):
		self.name = "Rain of Fire"

		self.num_targets = 9
		self.storm_radius = 7
	
		self.radius = 2
		self.range = RANGE_GLOBAL

		self.max_charges = 1

		self.tags = [Tags.Fire, Tags.Sorcery]
		self.level = 8

		self.max_channel = 10

		self.upgrades['chaos'] = (1, 7, "Chaos Storm", "Each meteor casts your Annihilate on [3:num_targets] enemy units within [4:radius] tiles")
		self.upgrades['dragons'] = (1, 8, "Rain of Dragons", "Each meteor has a 50% chance of casting your fire drake spell as well")
		self.upgrades['pyrostatic'] = (1, 8, "Pyrostatic Storm", "Each meteor casts your Lightning Bolt on up to [2:num_targets] enemies in line of sight")

		self.stats.append('storm_radius')


	def get_description(self):
		return ("Casts your fireball spell targeting [{num_targets}:num_targets] random tiles in a [{storm_radius}_tile:radius] radius each turn.\n"
				"This spell can be channeled for up to [{max_channel}_turns:duration].  The effect is repeated each turn the spell is channeled.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return self.caster.level.get_points_in_ball(x, y, self.get_stat('storm_radius') + self.get_stat('radius'))

	def cast(self, x, y, channel_cast=False):

		if not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y)), self.get_stat('max_channel'))
			return

		points_in_ball = list(self.caster.level.get_points_in_ball(x, y, self.get_stat('storm_radius')))

		if self.owner.level.tiles[x][y].is_wall():
			self.owner.level.make_floor(x, y)

		fireball = self.owner.get_or_make_spell(FireballSpell)
		fire_drake = self.owner.get_or_make_spell(SummonFireDrakeSpell)
		annihilate = self.owner.get_or_make_spell(AnnihilateSpell)
		lbolt = self.owner.get_or_make_spell(LightningBoltSpell) 

		for _ in range(self.get_stat('num_targets')):
			target = random.choice(points_in_ball)
			for _ in self.owner.level.act_cast(self.owner, fireball, target.x, target.y, pay_costs=False, queue=False):
				yield

			if self.get_stat('chaos'):
				self._cast_chaos(target, annihilate)

			if self.get_stat('dragons'):
				self._cast_dragons(target, fire_drake)

			if self.get_stat('pyrostatic'):
				self._cast_pyrostatic(target, lbolt)

	def _cast_chaos(self, target, annihilate):
		targets = self.owner.level.get_units_in_ball(target, self.get_stat('radius', base=4))
		targets = [t for t in targets if are_hostile(self.caster, t)]
		random.shuffle(targets)
		targets = targets[:self.get_stat('num_targets', base=3)]
		for t in targets:
			annihilate.origin_point = target
			self.owner.level.act_cast(self.owner, annihilate, t.x, t.y, pay_costs=False, instant=True)

	def _cast_dragons(self, target, fire_drake):
		if random.random() < .50:
			self.owner.level.act_cast(self.owner, fire_drake, target.x, target.y, pay_costs=False, instant=True)

	def _cast_pyrostatic(self, target, lbolt):
		for _ in range(self.get_stat('num_targets', base=2)):
			targets = self.owner.level.get_units_in_los(target)
			targets = [t for t in targets if are_hostile(t, self.owner)]
			if not targets:
				continue

			t = random.choice(targets)
			lbolt.origin_point = target
			self.owner.level.act_cast(self.owner, lbolt, t.x, t.y, pay_costs=False, instant=True)

from .AnnihilateSpell import AnnihilateSpell
from .FireballSpell import FireballSpell
from .LightningBoltSpell import LightningBoltSpell
from .SummonFireDrakeSpell import SummonFireDrakeSpell

