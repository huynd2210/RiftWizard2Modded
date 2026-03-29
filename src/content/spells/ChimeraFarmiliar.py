from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class ChimeraFarmiliar(Spell):

	def on_init(self):
		self.name = "Chimera Familiar"
		self.tags = [Tags.Chaos, Tags.Conjuration]
		self.level = 3
		self.max_charges = 3
		self.minion_health = 20
		self.minion_damage = 6
		self.minion_range = 4
		self.minion_resists = 0
		self.dark_casting = 0
		self.arcane_casting = 0
		self.nature_casting = 0
		self.minion_resists = 50
		self.upgrades['minion_resists'] = (50, 2)
		self.upgrades['max_charges'] = (2, 3)
		self.upgrades['nature_casting'] = (1, 1, "Nature Mimicry", "The Chimera will mimic nature sorcery spells as well")
		self.upgrades['dark_casting'] = (1, 1, "Dark Mimicry", "The Chimera will mimic dark sorcery spells as well")
		self.upgrades['arcane_casting'] = (1, 1, "Arcane Mimicry", "The Chimera will mimic arcane sorcery spells as well")

		self.must_target_walkable = True
		self.must_target_empty = True

	def get_tags(self):
		tags = [Tags.Fire, Tags.Lightning, Tags.Chaos]
		if self.get_stat('dark_casting'):
			tags.append(Tags.Dark)
		if self.get_stat('nature_casting'):
			tags.append(Tags.Nature)
		if self.get_stat('arcane_casting'):
			tags.append(Tags.Arcane)
		return tags

	def get_description(self):
		tagstr = ' or '.join(t.name for t in self.get_tags())
		return ("Summon a Chimera Familiar.\n"
				"The chimera has [{minion_damage}_fire:fire] damage and [{minion_damage}_lightning:lightning] damage attacks with a range of [{minion_range}_tiles:minion_range].\n"
			    "The chimera mimics your casts of %s [sorcery] spells if the target is in range and line of sight."
			    % ' or '.join('[' + t.name.lower() + ']' for t in self.get_tags())).format(**self.fmt_dict())

	def cast_instant(self, x, y):
		chimera = Unit()
		chimera.name = "Chimera"
		chimera.sprite.char = 'C'
		chimera.sprite.color = Tags.Sorcery.color
		chimera.max_hp = self.get_stat('minion_health')
		b1 = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Lightning)
		b1.cool_down = 2
		b2 = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), damage_type=Tags.Fire)
		b2.cool_down = 2
		chimera.spells.append(b1)
		chimera.spells.append(b2)
		chimera.spells.append(SimpleMeleeAttack(self.get_stat('minion_damage')))
		chimera.resists[Tags.Fire] = self.get_stat('minion_resists')
		chimera.resists[Tags.Lightning] = self.get_stat('minion_resists')
		chimera.buffs.append(FarmiliarBuff(self.caster, self.get_tags()))
		chimera.team = TEAM_PLAYER
		chimera.tags = [Tags.Living, Tags.Arcane]

		self.summon(chimera, Point(x, y))

from .FarmiliarBuff import FarmiliarBuff

