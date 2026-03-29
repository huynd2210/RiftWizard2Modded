from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ImpGateSpell(Spell):

	def on_init(self):
		self.name = "Imp Swarm"
		self.range = 0
		self.max_charges = 3
		self.duration = 7
		self.tags = [Tags.Enchantment, Tags.Conjuration, Tags.Chaos]
		self.level = 4

		self.minion_health = 5
		self.minion_damage = 3
		self.minion_duration = 11
		self.minion_range = 3
		self.num_summons = 2

		self.add_upgrade(ChaosBuddiesNew())
		self.upgrades['metalswarm'] = (1, 4, "Metal Swarm", "Imp swarm summons copper imps instead of spark imps, and furnace imps instead of fire imps.", "swarm")
		self.upgrades['darkswarm'] = (1, 3, "Dark Swarm", "Imp swarm summons rot imps, void imps, and insanity imps instead of fire, spark, and iron imps.", "swarm")

		self.imp_choices = [self.fire_imp, self.spark_imp, self.iron_imp]

	def fire_imp(self):
		unit = FireImp()
		apply_minion_bonuses(self, unit)
		return unit

	def spark_imp(self):
		unit = SparkImp()
		apply_minion_bonuses(self, unit)
		return unit

	def iron_imp(self):
		unit = IronImp()
		apply_minion_bonuses(self, unit)
		return unit

	def copper_imp(self):
		unit = CopperImp()
		apply_minion_bonuses(self, unit)
		return unit

	def furnace_imp(self):
		unit = FurnaceImp()
		apply_minion_bonuses(self, unit)
		return unit

	def tungsten_imp(self):
		unit = TungstenImp()
		apply_minion_bonuses(self, unit)
		return unit

	def rot_imp(self):
		unit = RotImp()
		apply_minion_bonuses(self, unit)
		return unit

	def void_imp(self):
		unit = VoidImp()
		apply_minion_bonuses(self, unit)
		return unit

	def insanity_imp(self):
		unit = InsanityImp()
		apply_minion_bonuses(self, unit)
		return unit

	def get_extra_examine_tooltips(self):
		return [self.fire_imp(), self.spark_imp(), self.iron_imp(), 
				self.spell_upgrades[2], 
				self.spell_upgrades[0], self.copper_imp(), self.furnace_imp(),
				self.spell_upgrades[1], self.rot_imp(), self.void_imp(), self.insanity_imp()]

	def get_imp_choices(self):
		if self.get_stat('metalswarm'):
			return [self.copper_imp, self.furnace_imp, self.tungsten_imp]
		elif self.get_stat('darkswarm'):
			return [self.rot_imp, self.void_imp, self.insanity_imp]
		else:
			return self.imp_choices

	def cast_instant(self, x, y):
		self.caster.apply_buff(ImpCallBuff(self), self.get_stat('duration'))

	def get_description(self):
		return ("Each turn, summon [{num_summons}_imps:num_summons] near the caster.\n"
				"Imps have [{minion_health}_HP:minion_health] and can fly.\n"
				"Imps have a ranged attack dealing [{minion_damage}_damage:minion_damage] with a [{minion_range}_tile:minion_range] range.\n"
				"Each imp is either a [fire], [iron:physical], or [spark:lightning] imp.\n"
				"The imps each last [{minion_duration}_turns:minion_duration], and this effect lasts [{duration}_turns:duration].").format(**self.fmt_dict())

from .ChaosBuddiesNew import ChaosBuddiesNew
from .ImpCallBuff import ImpCallBuff

