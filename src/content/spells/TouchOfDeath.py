from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class TouchOfDeath(Spell):

	def on_init(self):
		self.damage = 200
		self.element = Tags.Dark
		self.range = 1.5
		self.melee = True
		self.can_target_self = False
		self.max_charges = 9
		self.name = "Touch of Death"
		self.tags = [Tags.Dark, Tags.Sorcery]
		self.level = 2

		self.can_target_empty = False

		self.fire_damage = 0
		self.arcane_damage = 0
		self.physical_damage = 0
		self.upgrades['fire_damage'] = (200, 2, "Flametouch")
		self.upgrades['raise_vampire'] = (1, 3, 'Touch of the Vampire', 'When a [living] target dies to touch of death, it is raised as a friendly Vampire.', 'raising')
		self.upgrades['raise_reaper'] = (1, 4, 'Touch of the Reaper', 'When a [living] target dies to touch of death, it is raise as a friendly Reaper for [6:minion_duration] turns', 'raising')
		self.upgrades['hand_of_death'] = (1, 3, 'Hand of Death', 'Touch of death hits up to [4:num_targets] more adjacent targets')

	def get_vamp(self):
		vamp = Vampire()
		apply_minion_bonuses(self, vamp)
		vamp.buffs[0].spawner = self.get_vamp_bat
		return vamp

	def get_vamp_bat(self):
		bat = VampireBat()
		apply_minion_bonuses(self, bat)
		bat.buffs[0].spawner = self.get_vamp
		return bat

	def cast_instant(self, x, y):
		unit = self.caster.level.get_unit_at(x, y)
		targets = [unit]

		if self.get_stat('hand_of_death'):
			potential_extra_targets = [u for u in self.owner.level.get_units_in_ball(self.caster, 1, diag=True)]
			potential_extra_targets = [u for u in potential_extra_targets if are_hostile(self.caster, u) and u != unit]
			random.shuffle(potential_extra_targets)
			targets.extend(potential_extra_targets[:self.get_stat('num_targets', base=4)])

		for unit in targets:
			if not unit:
				continue

			unit.deal_damage(self.get_stat('damage'), self.element, self)
			if self.get_stat('fire_damage'):
				unit.deal_damage(self.get_stat('damage'), Tags.Fire, self)

			if not unit.is_alive() and Tags.Living in unit.tags:
				if self.get_stat('raise_vampire'):
					vampire = self.get_vamp()
					self.summon(vampire, Point(unit.x, unit.y))
				elif self.get_stat('raise_reaper'):
					reaper = Reaper()
					reaper.turns_to_death = self.get_stat('minion_duration', base=6)
					self.summon(reaper, Point(unit.x, unit.y))



	def get_description(self):
		return "Deal [{damage}_dark:dark] damage to one unit in melee range.".format(**self.fmt_dict())


