from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns




class WormOffering(Spell):

	def on_init(self):
		self.name = "Lumbriogenesis"
		self.level = 3
		self.tags = [Tags.Blood, Tags.Nature, Tags.Conjuration]
		self.max_charges = 2
		self.range = 1
		self.melee = True

		self.must_target_empty = True
		self.must_target_walkable = True

		self.target_empty = True

		# Ultimate Upgrades
		self.upgrades['toxic'] = (1, 6, "Toxogenesis", "Summons a toxic worm ball instead.  Toxic wormballs have a poison aura.", 'ultimate')
		self.upgrades['iron'] = (1, 5, "Mechanogenesis", "Summons an iron worm ball instead.  Iron wormballs have many resistances.", 'ultimate')
		self.upgrades['ghostly'] = (1, 5, "Ectogenesis", "Summons a ghost worm ball instead.  Ghost wormballs have many resistances, are undead, and teleport.", 'ultimate')

	def get_description(self):
		return ("Sacrifice half your HP rounded up and summon a wormball with that much hp.\n"
				"Wormballs regenerate 3 HP per turn and have a melee attack dealing damage equal to half their max HP.\n"
				"If you sacrificed 50 or more hp, summon a worm shambler instead of a worm ball.\n")

	def cast_instant(self, x, y):
		hp = self.caster.cur_hp // 2

		if not hp:
			return

		self.caster.cur_hp -= hp
		self.caster.level.event_manager.raise_event(EventOnSpendHP(self.caster, hp), self.caster)

		if self.get_stat('toxic'):
			unit = WormBallToxic(hp)
		elif self.get_stat('iron'):
			unit = WormBallIron(hp)
		elif self.get_stat('ghostly'):
			unit = WormBallGhostly(hp)
		else:
			unit = WormBall(hp)

		apply_minion_bonuses(self, unit)
		self.summon(unit, target=Point(x, y))

		self.owner.level.show_effect(self.caster.x, self.caster.y, Tags.Blood)

	def get_extra_examine_tooltips(self):
		return [WormBall(), WormBall(50), self.spell_upgrades[0], WormBallToxic(), self.spell_upgrades[1], WormBallIron(), self.spell_upgrades[2], WormBallGhostly()]	


