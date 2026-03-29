from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DeathShock(Spell):

	def on_init(self):
		self.name = "Death Shock"
		self.range = 9
		self.tags = [Tags.Sorcery, Tags.Dark, Tags.Lightning]
		self.max_charges = 6
		self.level = 5
		self.damage = 17
		self.cascade_range = 5

		self.can_target_empty = False

		self.upgrades['fire'] = (1, 5, 'Fire Shock', "After dealing [dark] and [lightning] damage, deals [fire] damage as well")
		self.upgrades['shield_burn'] = (3, 4, 'Shield Burn', "Before dealing damage, removes 3 SH")
		self.upgrades['corpse'] = (1, 4, 'Corpse Construct', "If Death Shock kills one or more enemies, summon an electric zombie with hp equal to half the total hp of all slain enemies.")

	def get_description(self):
		return ("Deal [{damage}_lightning:lightning] damage and [{damage}_dark:dark] damage to the target.\n"
				"If the target is slain, this effect bounces to a random enemy in line of sight up to [{cascade_range}_tiles:range] away.\n").format(**self.fmt_dict())

	def zombie(self):
		unit = BossSpawns.Stormtouched(Zombie())
		apply_minion_bonuses(self, unit)
		unit.max_hp = 0 # for tt
		return unit

	def get_extra_examine_tooltips(self):
		return self.spell_upgrades + [self.zombie()]

	def cast(self, x, y):

		unit = self.caster.level.get_unit_at(x, y)
		first_time = True
		targets_hit = 0
		delay = 5
		dtypes = [Tags.Lightning, Tags.Dark]
		if self.get_stat('fire'):
			dtypes.append(Tags.Fire)

		killed_hp = 0

		while unit or first_time:
			if unit and self.get_stat('shield_burn'):
				unit.remove_shields(self.get_stat('shield_burn'))
			for dtype in dtypes:
				target_point = Point(x, y) if first_time else unit
				self.caster.level.deal_damage(target_point.x, target_point.y, self.get_stat('damage'), dtype, self)
				for i in range(delay):
					yield
			if unit and unit.cur_hp <= 0:
				
				killed_hp += unit.max_hp

				candidates = self.caster.level.get_units_in_los(unit)
				candidates = [c for c in candidates if are_hostile(c, self.caster)]
				candidates = [c for c in candidates if distance(c, unit) <= self.get_stat('cascade_range')]
				if candidates:
					unit = random.choice(candidates)
				else:
					unit = None
			else:
				unit = None

			# Speed up near the end to prevent waiting
			targets_hit += 1
			if targets_hit > 3:
				delay = max(2, delay - targets_hit // 4)
			if targets_hit > 100:
				delay = 1
			first_time = False

		if self.get_stat('corpse') and killed_hp:
			unit = self.zombie()
			unit.max_hp = killed_hp // 2
			self.summon(unit)


