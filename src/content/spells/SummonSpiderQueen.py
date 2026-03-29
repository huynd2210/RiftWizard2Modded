from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class SummonSpiderQueen(Spell):

	def on_init(self):
		self.name = "Spider Queen"
		self.tags = [Tags.Nature, Tags.Conjuration]

		self.max_charges = 2
		self.level = 5

		self.upgrades["aether"] = (1, 3, "Aether Queen", "Summon an aether spider queen instead.", "species")
		self.upgrades["steel"] = (1, 3, "Steel Queen", "Summon a steel spider queen instead.", "species")
		self.upgrades['vampire'] = (1, 7, "Vampire Queen", "The Spider Queen and its babies can cast your Life Drain on a 4 turn cooldown.")

		self.must_target_walkable = True
		self.must_target_empty = True

		self.minion_damage = GiantSpider().spells[0].damage
		self.minion_health = 10

		self.num_summons = 4


	def fmt_dict(self):
		d = Spell.fmt_dict(self)
		d['queen_hp'] = 96 + self.get_stat('minion_health', base=0)
		d['spider_hp'] = 14 + self.get_stat('minion_health', base=0)
		return d

	def get_description(self):
		return ("Summon a spider queen.\n"
				"The spider queen has [{queen_hp}_HP:minion_health].\n"
				"The spider queen hatches [{num_summons}:num_summons] baby spiders every [12_turns:duration].\n"
				"Baby spiders have [3_HP:minion_health] and prefer to flee than attack, but they mature into giant spiders after [8_turns:duration] which have [{spider_hp}_HP:minion_health].\n"
				"Giant spiders and the spider queen have melee attacks which deal [{minion_damage}_physical:physical] physical damage and inflicts 10 turns of [poison].").format(**self.fmt_dict())

	def spawn_with_bonuses(self, base_spawner):
		unit = base_spawner()
		if self.get_stat('vampire'):
			grant_minion_spell(BloodTapSpell, unit, self.caster, cool_down=4)
		apply_minion_bonuses(self, unit)
		return unit

	def cast_instant(self, x, y):

		spawner = GiantSpider

		if self.get_stat('aether'):
			spawner = PhaseSpider
		if self.get_stat('steel'):
			spawner = SteelSpider

		unit = spawner()
		unit.max_hp = 96
		apply_minion_bonuses(self, unit)

		unit.name = "%s Queen" % unit.name
		unit.asset_name += '_mother'

		def babyspider():
			unit = spawner()
			unit.max_hp = 3
			apply_minion_bonuses(self, unit)
			unit.name = "Baby %s" % unit.name
			unit.asset_name += '_child'
			
			if self.get_stat('vampire'):
				#put the granting spell before the damage-setting since it's a baby, lmk if you want me to move it to after
				grant_minion_spell(BloodTapSpell, unit, self.caster, cool_down=4)
			
			for s in unit.spells:
				if hasattr(s, 'damage'):
					s.damage = 1

			unit.is_coward = True
			unit.buffs = [b for b in unit.buffs if not isinstance(b, SpiderBuff)]
			unit.buffs.append(MatureInto(lambda: self.spawn_with_bonuses(spawner), 8))
			unit.source = self
			return unit

		unit.spells.insert(0, SimpleSummon(babyspider, num_summons=self.get_stat('num_summons'), cool_down=12))
		if self.get_stat('vampire'):
			grant_minion_spell(BloodTapSpell, unit, self.caster, cool_down=4)

		self.summon(unit, target=Point(x, y))

from .BloodTapSpell import BloodTapSpell

