from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class GoatOffering(Spell):

	def on_init(self):
		self.name = "Goatia Offering"
		self.tags = [Tags.Blood, Tags.Dark, Tags.Nature, Tags.Conjuration]
		self.level = 2
		self.hp_cost = 5

		self.upgrades['reincarnation'] = (1, 3, "Reincarnation", "The Goatia reincarnates once upon death")
		self.upgrades['pain'] = (1, 3, "Pain Aura", "The Goatia deals [5:minion_damage] [dark] damage to any unit that damages it")
		self.upgrades['maggot_host'] = (1, 3, "Maggot Host", "On death, the Goatia spawns [2:num_summons] mind maggots")

		example = GoatHead()

		self.minion_health = example.max_hp
		self.minion_damage = example.spells[0].damage
		self.minion_range = example.spells[0].range

	def maggot(self):
		maggot = MindMaggot()
		return maggot

	def gotia(self):
		unit = GoatHead()
		apply_minion_bonuses(self, unit)

		if self.get_stat('reincarnation'):
			unit.buffs.append(ReincarnationBuff(1))
		if self.get_stat('pain'):
			unit.buffs.append(RetaliationBuff(self.get_stat('minion_damage'), Tags.Dark))
		if self.get_stat('maggot_host'):
			# Gets flat numsummons buffs... but not %age ones?  hmm.....  dont want to show num_summons on the unupgraded spell tho
			unit.buffs.append(SpawnOnDeath(self.maggot, 2 + self.get_stat('num_summons')))

		return unit

	def cast_instant(self, x, y):
		unit = self.gotia()
		self.summon(unit, target=Point(x, y))

	def get_extra_examine_tooltips(self):
		return [self.gotia()] + self.spell_upgrades

	def get_description(self):
		return "Summon a Goatia."


