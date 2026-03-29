from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonFloatingEye(Spell):

	def on_init(self):
		self.name = "Floating Eye"

		self.tags = [Tags.Eye, Tags.Arcane, Tags.Conjuration]
		self.level = 3
		self.max_charges = 6

		ex = FloatingEye()

		self.minion_health = ex.max_hp
		self.shields = ex.shields

		self.minion_duration = 16

		self.upgrades['stone_gaze'] = (1, 3, "Stone Gaze", "Floating Eye can cast your Petrify on a 3 turn cooldown.")
		self.upgrades['eyemage'] = (1, 4, "Eyemage", "Floating Eye can cast your [eye:eye] spells on 15 turn cooldowns.")
		self.upgrades['regen_shields'] = (1, 4, "Regenerating Shields", "Floating Eye gains 2 SH per turn up to 4 SH.")

		self.must_target_empty = True

	def eye(self):
		eye = FloatingEye()
		apply_minion_bonuses(self, eye)
		return eye

	def cast_instant(self, x, y):
		eye = self.eye()
		eye.team = TEAM_PLAYER

		p = self.caster.level.get_summon_point(x, y, flying=True)
		if p:
			if self.get_stat('eyemage'):
				for spell in self.caster.spells:
					if Tags.Eye in spell.tags and spell != self:
						grant_minion_spell(type(spell), eye, self.caster, cool_down=15)

			if self.get_stat('regen_shields'):
				eye.apply_buff(RegenShieldsBuff())

			if self.get_stat('stone_gaze'):
				grant_minion_spell(PetrifySpell, eye, self.caster, cool_down=3)

			self.summon(eye, p)

	def get_description(self):
		return ("Summon a floating eye.\n"
				"Floating eyes have [{minion_health}_HP:minion_health], [{shields}_SH:shields], fly, and passively blink.\n"
				#"Floating eyes have no attacks of their own, but will cast any other [eye] spells you know upon being summoned.\n"
				"Floating eyes vanish after [{minion_duration}_turns:minion_duration].").format(**self.fmt_dict())

	def get_extra_examine_tooltips(self):
		return [self.eye()] + self.spell_upgrades

from .PetrifySpell import PetrifySpell
from .RegenShieldsBuff import RegenShieldsBuff

