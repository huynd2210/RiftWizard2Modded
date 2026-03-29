from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ChannelMalevolence(Spell):

	def on_init(self):
		self.tags = [Tags.Fire, Tags.Dark, Tags.Sorcery]
		self.level = 8
		self.max_charges = 1
		self.num_targets = 4
		self.max_channel = 5
		self.damage = 14
		self.name = "Hatebolts"
		self.range = 0
		self.requires_los = False

		# Upgrades
		#  Radius
		#  extra DType
		#  tormentor charges

		self.upgrades['return'] = (1, 3, "Boomerang", "The bolts also return after they reach their target, damaging units in the middle a second time.")
		self.upgrades['toxic'] = (1, 3, "Toxic Hatred", "The bolts also [poison] enemies for [13_turns:duration]")
		self.upgrades['harvest'] = (1, 3, "Torment Harvest", "If this spell kills an enemy, gain a charge of Summon Fiery Tormentor")


	def get_description(self):
		return ("Fires bolts at [{num_targets}:num_targets] random enemies each turn, alternatingly dealing [{damage}_fire:fire] or [{damage}_dark:dark] damage to all units on the path.\n"
				"Can be channeled for up to 5 turns."
				"Afterwards, all remaining enemies deal 2 [fire] or [dark] damage to the caster.").format(**self.fmt_dict())


	def cast(self, x, y, channel_cast=False):

		if not channel_cast:
			self.caster.apply_buff(ChannelBuff(self.cast, Point(x, y), on_stop=self.on_stop), self.get_stat('max_channel'))
			return

		targets = [u for u in self.owner.level.units if are_hostile(self.caster, u)]
		random.shuffle(targets)

		wisps_left = self.get_stat('num_targets')
		target_idx = 0

		wisps = []

		is_fire_bolt = True
		while wisps_left and targets:
			target = targets.pop()
			pather = Unit()
			pather.flying = True

			path = self.owner.level.find_path(self.owner, target, pather, pythonize=True, unit_penalty=0)
			if not path:
				continue

			if self.get_stat('return'):
				ret_path = path[:-1]
				ret_path.reverse()
				path = path + ret_path
			else:
				path.reverse()

			if is_fire_bolt:
				dtype = Tags.Fire
			else:
				dtype = Tags.Dark
			is_fire_bolt = not is_fire_bolt

			wisps.append((path, dtype))
			wisps_left -= 1

		is_fire_bolt = True
		while any(wisp[0] for wisp in wisps):
			for path, dtype in wisps:
				if not path:
					continue

				p = path.pop()
				unit = self.owner.level.get_unit_at(p.x, p.y)


				self.owner.level.deal_damage(p.x, p.y, self.get_stat('damage'), dtype, self)
				
				if unit and self.get_stat('toxic'):
					unit.apply_buff(Poison(), self.get_stat('duration', base=13))

				if unit and not unit.is_alive() and self.get_stat('harvest'):
					spell = self.owner.get_spell(SummonFieryTormentor)
					if spell and spell.cur_charges < spell.get_stat('max_charges'):
						spell.cur_charges += 1


			yield

	def on_stop(self):
		self.owner.level.queue_spell(self.revenge())

	def revenge(self):
		wisps = []
		for u in self.owner.level.units:
			if not are_hostile(self.caster, u):
				continue

			dtype = random.choice([Tags.Dark, Tags.Fire])
			self.owner.level.show_path_effect(u, self.owner, dtype, minor=True, inclusive=False)
			self.owner.deal_damage(2, dtype, self)
			yield

from .SummonFieryTormentor import SummonFieryTormentor

