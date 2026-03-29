from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FaehauntGardenSpell(Spell):

	def on_init(self):
		self.name = "Faehaunt Garden"
		self.tags = [Tags.Enchantment, Tags.Arcane, Tags.Nature, Tags.Lightning, Tags.Conjuration]
		self.level = 6
		self.duration = 30
		self.max_charges = 3
		self.duration = 10
		self.minion_duration = 8
		self.range = 0

		example = ButterflyDemon()
		self.minion_health = example.max_hp
		self.minion_range = example.spells[0].range
		self.minion_damage = example.spells[0].damage

		self.upgrades['gnomes'] = (1, 4, "Guardian Gnomes", "Summon 6 electric gnomes on casting faehaunt garden.")
		self.upgrades['flies'] = (1, 4, "Fae Flies", "Summon a Fae Fly Swarm every 15 damage.")
		self.upgrades['glass'] = (1, 4, "Glass Garden", "Summon Glass Butterflies instead of Butterfly Demons.")

	def get_fae_flies(self):
		flies = FlyCloud()
		BossSpawns.apply_modifier(BossSpawns.Faetouched, flies)
		return flies

	def get_gnome(self):
		gnome = Gnome()
		BossSpawns.apply_modifier(BossSpawns.Stormtouched, gnome)
		return gnome

	def fmt_dict(self):
		result = Spell.fmt_dict(self)
		result['lightning_damage'] = result['minion_damage']
		result['arcane_damage'] = self.get_stat('minion_damage', base=9)
		return result

	def get_extra_examine_tooltips(self):
		return [ButterflyDemon(), self.spell_upgrades[0], self.get_gnome(), self.spell_upgrades[1], self.get_fae_flies(), self.spell_upgrades[2], GlassButterfly()]

	def get_description(self):
		return ("For [{duration}:duration] turns, whenever you deal 50 or more [lightning] or [arcane] damage, summon a butterfly demon.\n"
				"Butterfly demons fly and have [{minion_health}_HP:minion_health] and [3_SH:shields].\n"
				"Butterfly demons have [lightning] and [arcane] beam attacks which deal [{lightning_damage}_lightning:lightning] and [{arcane_damage}_arcane:damage], both with a range of [{minion_range}_tiles:minion_range]."
				" The arcane beam can melt through walls.\n"
				"Butterfly demons are immune to [lightning], [arcane] and [dark] damage, but take 50% extra damage from [ice] and double damage from [holy].\n"
				"Butterfly demons last [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def cast_instant(self, x, y):
		self.caster.apply_buff(FaehauntGardenBuff(self), self.get_stat('duration'))

		if self.get_stat('gnomes'):
			for _ in range(self.get_stat('num_summons', base=6)):
				gnome = self.get_gnome()
				apply_minion_bonuses(self, gnome)
				self.summon(gnome)

from .FaehauntGardenBuff import FaehauntGardenBuff

