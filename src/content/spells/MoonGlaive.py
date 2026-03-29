from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class MoonGlaive(Spell):

	def on_init(self):
		self.name = "Moon Glaive"

		self.tags = [Tags.Metallic, Tags.Arcane, Tags.Sorcery]
		self.level = 2

		self.max_charges = 12
		self.range = 9
		self.damage = 7

		self.upgrades['los_damage'] = (1, 4, "Glimmerblade", "Deals [1_arcane:arcane] damage to all enemies in LOS of the target.  This damage is fixed and cannot be buffed.")
		self.upgrades['lightning_damage'] = (1, 4, "Electroblade", "Deals [7_lightning:lightning] damage to up to [3:num_targets] enemies up to [2_tiles:radius] away from the blade's destination.")
		self.upgrades['recharge'] = (1, 3, "Steelshaping", "Regain a charge of another random Metallic spell.")
		#self.add_upgrade(AetherBlade())

		self.must_target_empty = True

	def get_impacted_tiles(self, x, y):
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:]: 
			yield p

	def cast(self, x, y, returning=False):

		# deal damage along the beam and show proj effect
		damaged_units = set()
		for p in self.caster.level.get_points_in_line(self.caster, Point(x, y))[1:]:
			self.caster.level.projectile_effect(p.x, p.y, proj_name='moon_glaive', proj_origin=self.caster, proj_dest=Point(x, y))
			yield
			if self.caster.level.get_unit_at(p.x, p.y):
				damaged_units.add(self.caster.level.get_unit_at(p.x, p.y))
				self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Arcane, self)
				yield
				self.caster.level.deal_damage(p.x, p.y, self.get_stat('damage'), Tags.Physical, self)
			else:
				self.caster.level.show_effect(p.x, p.y, Tags.Arcane, minor=True)
			if self.get_stat('los_damage'):
				possible_targets = self.caster.level.get_units_in_los(p)
				possible_targets = [t for t in possible_targets if are_hostile(t, self.caster)]
				#prevent Glimmerblade from damaging the same enemy multiple times
				possible_targets = [t for t in possible_targets if not t in damaged_units]
				
				for target in possible_targets:
					damaged_units.add(self.caster.level.get_unit_at(target.x, target.y))
					self.caster.level.deal_damage(target.x, target.y, self.get_stat('los_damage'), Tags.Arcane, self)

		if self.get_stat('lightning_damage'):
			possible_targets = self.caster.level.get_units_in_ball(Point(x, y), self.get_stat('radius', base=2))
			possible_targets = [t for t in possible_targets if are_hostile(t, self.caster)]
			random.shuffle(possible_targets)
			for i in range(self.get_stat('num_targets', base=3)):
				if possible_targets:
					target = random.choice(possible_targets)
					possible_targets.remove(target)
					self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), Tags.Lightning, self)

		if self.get_stat('recharge'):
			valid_spells = [s for s in self.caster.spells if Tags.Metallic in s.tags and s != self]
			valid_spells = [s for s in valid_spells if s.cur_charges < s.get_stat('max_charges')]
			
			if valid_spells:
				affected_spell = random.choice(valid_spells)
				affected_spell.cur_charges += self.get_stat('recharge') #in case we want to change it to more than 1, we can just change the upgrade amt
				affected_spell.cur_charges = min([affected_spell.get_stat('max_charges'), affected_spell.cur_charges])

		# Make unit
		unit = Unit()
		unit.tags = [Tags.Metallic, Tags.Arcane, Tags.Construct]
		unit.name = "Moon Glaive"
		unit.asset_name = "glaive_placeholder"
		unit.max_hp = 16
		for dtype in [Tags.Physical, Tags.Fire, Tags.Ice, Tags.Poison, Tags.Dark, Tags.Holy, Tags.Lightning, Tags.Arcane]:
			unit.resists[dtype] = 100


		unit.stationary = True
		unit.flying = True

		summoned_unit = self.summon(unit, target=(Point(x, y)))
		if not summoned_unit:
			return

		# apply buff
		self.caster.apply_buff(MoonGlaiveBuff(self, unit), duration=2)

	def get_description(self):
		return ("Deals [{damage}_arcane:arcane] and [{damage}_physical:physical] damage in a line to target empty tile."
				"The glaive will linger on the target tile for 1 turn, and return at the end of your next turn, dealing damage again.").format(**self.fmt_dict())

from .AetherBlade import AetherBlade
from .MoonGlaiveBuff import MoonGlaiveBuff

