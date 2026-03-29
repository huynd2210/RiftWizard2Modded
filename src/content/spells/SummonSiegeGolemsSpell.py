from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonSiegeGolemsSpell(Spell):

	def on_init(self):
		from Spells import InfernoCannon
		self.name = "Siege Golems"
		self.tags = [Tags.Fire, Tags.Conjuration, Tags.Metallic]
		self.level = 4
		self.max_charges = 3
		self.range = 5

		self.minion_damage = 30
		self.minion_range = 15
		self.radius = 3

		self.minion_health = InfernoCannon().max_hp
		self.num_summons = 3

		self.upgrades['assistant_cannoneers'] = (1, 3, "Assistant Cannoneers", "In addition to Siege Golems, summon 5 Goblin Assistants that can repair and operate inferno cannons.")
		self.upgrades['recycling'] = (1, 5, "Recycling", "Constructs and Metallic units killed by Inferno Cannons are summoned as Siege Golems.")
		self.upgrades['chaos_cannon'] = (1, 7, "Chaos Cannon", "Instead of summoning Siege Golems, summon Chaos Siege Golems. Chaos Siege Golems make a Chaos Cannon that shoots a Fire projectile, a Lightning projectile, and a Physical projectile with lowered radiuses.")

		#Upgrade- fires cluster firebombs instead of just explosions?

	def get_description(self):
		return ("Summons a crew of [{num_summons}:num_summons] siege golems.\n"
				"The siege golems will assemble an inferno cannon, or operate one if it is within [3_tiles:range].\n"
				"The inferno cannon deals [{minion_damage}_fire:fire] damage to units in a [{radius}_tile:radius] radius.\n"
				"The cannon will explode when destroyed, dealing [30_fire:fire] damage to units in a [3_tile:radius] radius.\n".format(**self.fmt_dict()))


	def cannon(self):
		unit = Unit()
		unit.tags = [Tags.Construct, Tags.Metallic, Tags.Fire]
		
		unit.max_hp = 24
		unit.name = "Inferno Cannon"
		unit.stationary = True

		unit.resists[Tags.Physical] = 50
		unit.resists[Tags.Fire] = -100

		cannonball = None
		if not self.get_stat('chaos_cannon'):
			
			cannonball = SimpleRangedAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), radius=self.get_stat('radius'), damage_type=Tags.Fire)
			cannonball.name = "Fire Blast"

			if self.get_stat('recycling'):
				def try_raise(caster, unit):
					if (not unit.is_alive()) and ((Tags.Metallic in unit.tags) or (Tags.Construct in unit.tags)):
						g = self.golem()
						g.max_hp = unit.max_hp
						if unit.flying:
							g.flying = True
							g.asset_name = "golem_siege_flying"
							g.name = "Flying Siege Golem"
						self.summon(g, unit)

				cannonball.onhit = try_raise
		else:
			cannonball = ChaosCannonball()
			cannonball.range = self.get_stat('minion_range')
			cannonball.damage = self.get_stat('minion_damage')
			unit.asset_name = "inferno_cannon_chaos"
		unit.spells = [cannonball]

		unit.buffs.append(DeathExplosion(damage=self.get_stat('minion_damage'), damage_type=Tags.Fire, radius=1))

		unit.max_hp = 18
		return unit

	def golem(self):
		golem = SiegeOperator(self.cannon)
		golem.spells[2].range = 3
		golem.spells[1].heal = 2
		golem.name = "Golem Siege Mechanic"
		golem.asset_name = "golem_siege"
		golem.max_hp = 25
		golem.tags = [Tags.Metallic, Tags.Construct]
		apply_minion_bonuses(self, golem)

		if self.get_stat('chaos_cannon'):
			golem.asset_name = "golem_siege_chaos"
			golem.name = "Chaos Golem Siege Mechanic"

		return golem

	def get_assistant(self):
		assistant = SiegeOperator(self.cannon)
		assistant.spells.remove(assistant.spells[3])
		assistant.name = "Goblin Siege Assistant"
		assistant.max_hp = 6
		assistant.asset_name = "goblin_cannon_crew"
		assistant.tags = [Tags.Living]
		apply_minion_bonuses(self, assistant)

		return assistant

	def cast(self, x, y):
		for i in range(self.get_stat('num_summons')):
			golem = self.golem()
			self.summon(golem, target=Point(x, y))
			yield
		if self.get_stat('assistant_cannoneers'):
			for i in range(self.get_stat('num_summons')+2):
				assistant = self.get_assistant()
				self.summon(assistant, target=Point(x, y))
				yield

	def get_extra_examine_tooltips(self):
		return [self.cannon(), self.golem(), self.spell_upgrades[0], self.get_assistant(), self.spell_upgrades[1], self.spell_upgrades[2]]

from .ChaosCannonball import ChaosCannonball

