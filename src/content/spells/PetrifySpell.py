from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class PetrifySpell(Spell):

	def on_init(self):
		self.range = 8
		self.max_charges = 20
		self.name = "Petrify"
		self.requires_los = False

		self.duration = 10

		self.upgrades['glassify'] = (1, 3, 'Glassify', 'Turn the target to glass instead of stone.  Glass targets have -100 physical resist.')
		self.upgrades['arcane_conductivity'] = (1, 3, "Arcane Conductivity", "Target loses [100_arcane:arcane] resist.")
		self.upgrades['petrified_animation'] = (1, 3, "Rocky Servitude", "On death, raise target as a golem.") #will add extra examine tooltip

		self.tags = [Tags.Arcane, Tags.Enchantment]
		self.level = 2

	def create_golem(self, evt):
		u = evt.unit
		golem = Golem()
		golem.max_hp = u.max_hp
		if u.flying:
			golem.name = "Flying Golem"
			golem.asset_name = "golem_flying"
			golem.flying = True
		self.summon(golem, u)

	def cast(self, x, y):

		target = self.caster.level.get_unit_at(x, y)
		if not target:
			return

		self.caster.level.deal_damage(x, y, 0, Tags.Physical, self)
		buff = PetrifyBuff() if not self.get_stat('glassify') else GlassPetrifyBuff()
		if self.get_stat('arcane_conductivity'):
			buff.resists[Tags.Arcane] = -100
		if self.get_stat('petrified_animation'):
			buff.owner_triggers[EventOnDeath] = self.create_golem
		target.apply_buff(buff, self.get_stat('duration'))
		yield

	def get_description(self):
		desc = "Inflict [petrify] on the target for [{duration}_turns:duration].\n"
		desc += text.petrify_desc
		return desc.format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return self.spell_upgrades + [Golem()]


