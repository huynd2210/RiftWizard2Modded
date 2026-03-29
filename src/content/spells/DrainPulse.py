from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class DrainPulse(Spell):

	def on_init(self):
		self.tags = [Tags.Dark, Tags.Blood, Tags.Sorcery]
		self.damage = 13
		self.max_charges = 3
		self.level = 4
		self.radius = 8
		self.range = 0
		self.hp_cost = 4
		self.name = "Drain Pulse"

		#Upgrade ideas:
		# Summon a horde of snakes per damage dealt.. or flies... or... something?
		# Overhealing converted to lightning and arcane energy
		# Raise kills as bloodghasts
		# +3 radius
		# Repeat pulse
		# Redeal dealt damage as holy (arcane?) 4SP

		self.upgrades['felomancy'] = (1, 4, "Felomancy", "Slain targets are raised as cursed cats.")
		self.upgrades['ursomancy'] = (1, 4, "Ursomancy", "Healing over the wizards max health is converted into blood bears.")
		self.upgrades['radius'] = (3, 4)

	def get_description(self):
		return ("Deals [{damage}:damage] [dark] and [poison] damage to units in a [{radius}_tile:radius] burst.\n"
				"You are healed for half the damage dealt.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		radius = self.get_stat('radius')
		return [p for stage in Burst(self.caster.level, Point(x, y), radius) for p in stage]

	def cast(self, x, y):
		dmg = 0

		kills = []

		for stage in Burst(self.caster.level, Point(x, y), self.get_stat('radius')):
			for point in stage:
				if point == Point(x, y):
					continue
				unit = self.owner.level.get_unit_at(*point)
				dmg += self.owner.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Dark, self)
				if unit and not unit.is_alive():
					kills.append(unit)
			yield

		back_burst_stages = reversed([s for s in Burst(self.caster.level, Point(x, y), self.get_stat('radius'))])

		for stage in back_burst_stages:
			for point in stage:
				if point == Point(x, y):
					continue

				unit = self.owner.level.get_unit_at(*point)
				dmg += self.owner.level.deal_damage(point.x, point.y, self.get_stat('damage'), Tags.Poison, self)
				if unit and not unit.is_alive():
					kills.append(unit)
			yield

		if dmg > 1:
			heal = (dmg // 2)
			max_heal = self.caster.max_hp - self.caster.cur_hp
			overheal = heal - max_heal
			self.caster.heal(heal, self)

			if self.get_stat('ursomancy') and overheal > 0:
				num_bears = (overheal // 75) + 1
				bear_hp = overheal / num_bears

				for _ in range(int(num_bears)):
					bear = BloodBear()
					apply_minion_bonuses(self, bear)
					bear.max_hp = bear_hp
					self.summon(bear)

		if self.get_stat('felomancy'):
			for u in kills:
				cat = BlackCat()
				apply_minion_bonuses(self, cat)
				self.summon(cat, target=u)


