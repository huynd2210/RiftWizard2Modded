from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class FlockOfEaglesSpell(Spell):

	def on_init(self):

		self.name = "Flock of Eagles"

		self.minion_health = 18
		self.minion_damage = 6
		self.minion_range = 5
		self.num_summons = 3
		self.shields = 0

		self.max_charges = 3

		self.upgrades['num_summons'] = (4, 6, "Army of Eagles")
		self.upgrades['shields'] = (3, 3, "Shielded Eagles")
		self.upgrades['thunderbirds'] = (1, 5, "Thunder Claw", "Eagles gain your Thunder Strike spell on a 15 turn cool down.")
		self.upgrades['awe'] = (1, 3, "Untouchable Majesty", "Eagles deal 1 [holy] damage to anyone dealing them damage.")

		self.range = 0

		self.level = 5
		self.tags = [Tags.Conjuration, Tags.Nature, Tags.Holy]

	def get_extra_examine_tooltips(self):
		return [self.make_eagle()] + self.spell_upgrades

	def get_description(self):
		return ("Summons [{num_summons}_eagles:num_summons] near the caster.\n"
				"Eagles have [{minion_health}_HP:minion_health] and can fly.\n"
				"Eagles have a melee attack which deals [{minion_damage}_physical:physical] damage.\n"
				"Eagles also have a [{minion_range}_tile:range] leap attack which deals [{minion_damage}_physical:physical] damage.").format(**self.fmt_dict())

	def make_eagle(self):
			eagle = Unit()
			eagle.name = "Eagle"

			dive = LeapAttack(damage=self.get_stat('minion_damage'), range=self.get_stat('minion_range'), is_leap=True)
			peck = SimpleMeleeAttack(damage=self.get_stat('minion_damage'))

			dive.name = 'Dive'
			peck.name = 'Claw'

			eagle.spells.append(peck)
			eagle.spells.append(dive)
			eagle.max_hp = self.get_stat('minion_health')
			eagle.team = self.caster.team

			eagle.flying = True
			eagle.tags = [Tags.Living, Tags.Holy, Tags.Nature]

			eagle.shields = self.get_stat('shields')

			if self.get_stat('thunderbirds'):
				grant_minion_spell(ThunderStrike, eagle, self.caster, cool_down=15)

			if self.get_stat('awe'):
				eagle.buffs.append(RetaliationBuff(damage=1, dtype=Tags.Holy))

			return eagle

	def cast_instant(self, x, y):
		for i in range(self.get_stat('num_summons')):
			eagle = self.make_eagle()
			self.summon(eagle, Point(x, y))

from .ThunderStrike import ThunderStrike

