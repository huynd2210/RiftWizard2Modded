from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class AngelicChorus(Spell):

	def on_init(self):
		self.name = "Choir of Angels"

		self.minion_health = 10
		self.shields = 1
		self.minion_duration = 10
		self.num_summons = 4
		self.heal = 1
		self.minion_damage = 2
		self.radius = 5

		self.range = 7

		self.tags = [Tags.Holy, Tags.Conjuration]
		self.level = 3

		self.max_charges = 3

		self.upgrades['cast_deathbolt'] = (1, 4, "Dual Angels", "Angels can cast your Death Bolt on a 4 turn cooldown.") #minor, silly issue: the angel's Sing kills the undead lol
		self.upgrades['conversion'] = (1, 5, "Mercy", "When an enemy is healed for a cumulative total more than its max health, it becomes an ally.")
		self.upgrades['num_summons'] = (4, 5, "Massive Chorus")

	def get_description(self):
		return ("Summons a choir of [{num_summons}:num_summons] angelic singers.\n"
				"The singers have [{minion_health}_HP:minion_health], [{shields}_SH:shields], 50% resistance to [fire] and [holy] damage, and 100% resistance to [dark] damage.\n"
				"The angels can sing, dealing [{minion_damage}_fire:fire] and [{minion_damage}_holy:holy] damage to all [undead], [demon], and [dark] units in a [{radius}_tile:radius] radius. "
				"[Living] and [holy] units in the song's radius are healed for [{heal}_HP:heal].\n"
				"The angels vanish after [{minion_duration}:minion_duration] turns.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return [Point(x, y)]

	def angel(self):
		angel = Unit()
		angel.name = "Angelic Singer"
		angel.max_hp = self.get_stat('minion_health')
		angel.shields = self.get_stat('shields')
		
		song = AngelSong()
		song.damage = self.get_stat('minion_damage')
		song.heal = self.get_stat('heal')
		song.radius = self.get_stat('radius')
		song.conversion = self.get_stat('conversion')
		
		angel.spells.append(song)

		angel.flying = True
		angel.tags = [Tags.Holy]
		angel.resists[Tags.Holy] = 50
		angel.resists[Tags.Fire] = 50
		angel.resists[Tags.Dark] = 100

		angel.sprite.char = 'a'
		angel.sprite.color = Tags.Holy.color

		angel.turns_to_death = self.get_stat('minion_duration')
		return angel

	def cast(self, x, y):

		for i in range(self.get_stat('num_summons')):
			angel = self.angel()
			
			if self.get_stat('cast_deathbolt'):
				grant_minion_spell(DeathBolt, angel, self.caster, cool_down=4)

			self.summon(angel, Point(x, y))
			yield

	def get_extra_examine_tooltips(self):
		return [self.angel()] + self.spell_upgrades

from .AngelSong import AngelSong
from .DeathBolt import DeathBolt

