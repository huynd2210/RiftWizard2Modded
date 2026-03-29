from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonStormDrakeSpell(Spell):

	def on_init(self):
		self.name = "Storm Drake"
		self.range = 4
		self.max_charges = 2
		self.tags = [Tags.Lightning, Tags.Conjuration, Tags.Dragon]
		self.level = 4

		self.minion_health = 45
		self.minion_damage = 8
		self.breath_damage = StormDrake().spells[0].damage
		self.minion_range = 7
		
		self.upgrades['storm_legion'] = (1, 4, "Storm Summoning", "Whenever you cast Storm Drake, up to [2:num_summons] lightning storms in line of sight of the target are converted into drakes")
		self.upgrades['ghost_drake'] = (1, 3, "Ghost Drake", "Summoned Storm Drakes are ghostly.")
		self.upgrades['drake_swap'] = (1, 1, "Drake Swap", "Whenever you target a summoned Storm Drake with a lightning spell, swap places with it.")
		self.upgrades['dragon_mage'] = (1, 5, "Dragon Mage", "Summoned Storm Drakes can cast your Chain Lightning with a 16 turn cooldown.\n")
	
		self.must_target_empty = True

	def get_extra_examine_tooltips(self):
		return [self.drake(), self.spell_upgrades[0], self.spell_upgrades[1], BossSpawns.apply_modifier(BossSpawns.Ghostly, self.drake()), self.spell_upgrades[2], self.spell_upgrades[3]]

	def drake(self):
		drake = StormDrake()
		drake.max_hp = self.get_stat('minion_health')
		drake.spells[0].damage = self.get_stat('breath_damage')
		drake.spells[0].range = self.get_stat('minion_range')
		drake.spells[1].damage = self.get_stat('minion_damage')
		return drake

	def cast_instant(self, x, y):
		summon_targets = [Point(x, y)]

		if self.get_stat('storm_legion'):
			extra_targets = [t for t in self.caster.level.iter_tiles() if self.caster.level.can_see(x, y, t.x, t.y) and isinstance(t.cloud, StormCloud)]
			random.shuffle(extra_targets)
			extra_targets = extra_targets[:self.get_stat('num_summons', base=2)]
			for t in extra_targets:
				t.cloud.kill()
			summon_targets.extend(extra_targets)

		for t in summon_targets:
			drake = self.drake()

			if self.get_stat('drake_swap'):
				drake.buffs.append(LightningSwapBuff(self))

			if self.get_stat('dragon_mage'):
				dragon_spell = ChainLightningSpell()
				dragon_spell.statholder = self.caster
				dragon_spell.max_charges = 0
				dragon_spell.cur_charges = 0
				dragon_spell.cool_down = 16
				drake.spells.insert(1, dragon_spell)

			if self.get_stat('ghost_drake'):
				BossSpawns.apply_modifier(BossSpawns.Ghostly, drake)

			self.owner.level.show_beam(Point(x, y), t, Tags.Lightning, minor=True)
			self.summon(drake, t)

	def get_description(self):
		return ("Summon a storm drake at target square.\n"
				"Storm drakes have [{minion_health}_HP:minion_health], fly, and have [100_lightning:lightning] resist.\n"
				"Storm drakes have a breath weapon which creates storm clouds that deal [{breath_damage}_lightning:lightning] damage.\n"
				"Storm drakes have a melee attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

from .ChainLightningSpell import ChainLightningSpell
from .LightningSwapBuff import LightningSwapBuff

