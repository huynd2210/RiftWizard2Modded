from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class StarwhaleDream(Spell):

	def on_init(self):
		self.name = "Dream the Starwhale"

		self.max_channel = 21

		self.max_charges = 1
		self.range = 10
		self.level = 8
		self.tags = [Tags.Nature, Tags.Ice, Tags.Arcane, Tags.Conjuration]

		self.whale = None

		# upgrade 1: 2 whales (and open up the numsummons can o worms) "multiwhale"
		# upgrade 2: aura freezes for 4 turns "icy dream"
		# upgrade 3: you and the whale heal for all arcane damage dealt during channel "Starbasking"

		self.upgrades['starhost'] = (1, 5, "Starhost", "The whale gains the ability to summon [2:num_summons] starswimmers for [10:minion_duration] turns on a 6 turn cooldown")
		self.upgrades['icedream'] = (1, 4, "Ice Dream", "The whale's aura applies freeze for [2:duration] turns")
		self.upgrades['starbask'] = (1, 4, "Starbask", "You and the whale heal for 50% of all [arcane] damage dealt during the channel")

	def get_description(self):
		return ("Summon a Starwhale.  Channel for up to 20 turns, unsummon the starwhale and freeze yourself for 3 turns afterwards.")

	def get_impacted_tiles(self, x, y):
		return self.owner.level.get_points_in_ball(x, y, 1, diag=True)

	def can_cast(self, x, y):

		test_whale = self.Starwhale()
		if not self.owner.level.can_stand(x, y, test_whale):
			return False

		return Spell.can_cast(self, x, y)

	def Starwhale(self):
		unit = Unit()
		unit.radius = 1
		unit.asset_name = "starwhale"
		unit.name = "Starwhale"

		unit.tags = [Tags.Nature, Tags.Ice, Tags.Arcane, Tags.Living]

		unit.flying = True

		unit.max_hp = 2600

		aura = DamageAuraBuff(damage=5, radius=10, damage_type=[Tags.Arcane, Tags.Ice])
		aura.name = "Ice Crystal Aura"
		if self.get_stat('icedream'):
			def apply_freeze(unit):
				unit.apply_buff(FrozenBuff(), self.get_stat('duration', base=2))

			aura.on_hit = apply_freeze
		unit.buffs = [aura]

		if self.get_stat('starbask'):
			unit.buffs.append(Starbask())

		freezebreath = IceBreath()
		freezebreath.damage = 65
		freezebreath.cool_down = 4
		freezebreath.range = 13

		gore = SimpleMeleeAttack(damage=75, damage_type=Tags.Arcane)

		unit.spells = [freezebreath, gore]

		if self.get_stat("starhost"):
			starfish = SimpleSummon(StarSwimmer, num_summons=self.get_stat('num_summons', base=2), duration=10)
			starfish.cool_down = 5
			unit.spells.insert(0, starfish)

		return unit

	def cast(self, x, y, channel_cast=False):

		if not channel_cast:

			for t in self.get_impacted_tiles(x, y):
				if not self.owner.level.tiles[t.x][t.y].can_fly:
					self.owner.level.make_chasm(t.x, t.y)

			if self.whale:
				self.whale.kill(trigger_death_event=False)
				self.whale = None

			buff = ChannelBuff(self.cast, Point(x, y), on_stop = self.on_channel_stop)
			buff.resists[Tags.Arcane] = 100
			buff.resists[Tags.Ice] = 100
			buff.stack_type = STACK_REPLACE

			self.caster.apply_buff(buff, self.get_stat('max_channel'))
			whale = self.Starwhale()
			apply_minion_bonuses(self, whale)
			self.whale = self.summon(whale, target=Point(x, y))

			if self.get_stat('starbask'):
				self.owner.apply_buff(Starbask())

			return

		yield

	def on_channel_stop(self):
		if self.whale:
			self.whale.kill(trigger_death_event=False)
			self.whale = None

		self.owner.remove_buffs(Starbask)
		self.owner.level.queue_spell(self.do_freeze())

	def do_freeze(self):
		self.owner.apply_buff(FrozenBuff(), 3)
		yield

	def get_extra_examine_tooltips(self):
		return [self.Starwhale()]

from .Starbask import Starbask

