from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class StampedeFormSpell(Spell):

	def on_init(self):
		self.name = "Stampede Form"
		self.tags = [Tags.Nature, Tags.Conjuration, Tags.Enchantment]
		self.level = 4
		self.max_charges = 3
		self.duration = 12
		self.minion_duration = 12
		self.range = 0
		self.damage = 14
		self.num_summons = 10

		# Fae Stampede - gain arcane resist, faephants, can cast arcane spells and not end 
		# Burning Stampede - gain fire reists, burning elephants, can cast fire spells and not end
		# Metal Stampede - gain phys, fire, light resist, metal elephants, can cast metal spells and not end

		self.upgrades['fae'] = (1, 6, "Fae Stampede", "Summon Faetouched elephants instead of normal ones.  Gain 50 arcane resist.  [Arcane] spells do not end elephant form.")
		self.upgrades['burning'] = (1, 7, "Burning Stampede", "Summon Burning elephants instead of normal ones.  Gain 50 fire resist.  [Fire] spells do not end elephant form.")
		self.upgrades['metallic'] = (1, 7, "Metal Stampede", "Summon Metallic elephants instead of normal ones.  Gain 25 fire and 50 lightning resist.  [Metallic] spells do not end elephant form.")
	
	def get_description(self):
		return ("Become a pachyderm and also summon [{num_summons}:num_summons] pachyderms around you.\n"
				"While in pachyderm form, you can walk over enemies, knocking them away and dealing [{damage}_physical:physical] damage to them.\n"
				"Gain 50 [physical] resist in pachyderm form.\n"
				"When you cast a spell, stampede form ends and all the elephants are unsummoned.").format(**self.fmt_dict())

	def get_elephant(self):
		elephant = Elephant()

		if self.get_stat('fae'):
			BossSpawns.apply_modifier(BossSpawns.Faetouched, elephant)

		if self.get_stat('burning'):
			BossSpawns.apply_modifier(BossSpawns.Flametouched, elephant)

		if self.get_stat('metallic'):
			BossSpawns.apply_modifier(BossSpawns.Metallic, elephant)

		apply_minion_bonuses(self, elephant)
		return elephant

	def cast(self, x, y):
		buff = ElephantFormBuff(self)
		self.owner.apply_buff(buff, self.get_stat('duration'))
		
		for i in range(self.get_stat('num_summons')):
			elephant = self.get_elephant()
			self.summon(elephant)
			buff.elephants.append(elephant)
			yield

	def get_extra_examine_tooltips(self):
		return [self.get_elephant()] + self.spell_upgrades

from .ElephantFormBuff import ElephantFormBuff

