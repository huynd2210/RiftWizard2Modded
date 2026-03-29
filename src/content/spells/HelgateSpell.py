from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class HelgateSpell(Spell):

	def on_init(self):
		self.name = "Gates of Helheim"
		self.tags = [Tags.Dark, Tags.Lightning, Tags.Conjuration]
		self.level = 8

		self.max_charges = 13

		self.range = 0

		example = Elf()

		self.minion_health = example.max_hp
		self.minion_damage = example.spells[0].damage
		self.minion_range = example.spells[0].range

		self.upgrades['aelf_horde'] = (1, 5, "Aelf Horde", "The spawn time is shortened to 4 to 5 turns instead.")
		self.upgrades['fae_aelves'] = (1, 6, "Fae Aelves", "The Spawners spawn Fae Aelves instead of normal Aelves.")
		self.upgrades['elite_aelves'] = (1, 8, "Elite Aelves", "The Spawners spawn Aelf Lightning Artists instead of normal Aelves.")

	def get_description(self):
		return "Summons an Aelf spawner at a random location.".format(**self.fmt_dict())

	def elf(self):
		unit = Elf()
		apply_minion_bonuses(self, unit)
		return unit

	def fae_elf(self):
		unit = Elf()
		BossSpawns.apply_modifier(BossSpawns.Faetouched, unit)
		apply_minion_bonuses(self, unit)
		return unit

	def elite_elf(self):
		unit = ElfLightningLord()
		apply_minion_bonuses(self, unit)
		return unit

	def cast(self, x, y):
		elf = self.elf
		if self.get_stat('fae_aelves'):
			elf = self.fae_elf
		if self.get_stat('elite_aelves'):
			elf = self.elite_elf
		gate = monster_spawner(elf)
		if self.get_stat('aelf_horde'):
			gate.get_spell(SimpleSummon).cool_down = random.randint(4, 5)
			gate.cool_downs[gate.get_spell(SimpleSummon)] = gate.get_spell(SimpleSummon).cool_down
		apply_minion_bonuses(self, gate)
		result = self.summon(gate, radius=99, sort_dist=False)
		if result:
			self.owner.level.show_path_effect(self.caster, result, [Tags.Dark, Tags.Lightning], minor=True)
		yield

	def get_extra_examine_tooltips(self):
		return [self.elf(), self.spell_upgrades[0], self.spell_upgrades[1], self.fae_elf(), self.spell_upgrades[2], self.elite_elf()]


