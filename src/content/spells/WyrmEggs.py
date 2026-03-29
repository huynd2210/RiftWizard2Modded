from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WyrmEggs(Spell):

	def on_init(self):
		self.name = "Wyrm Eggs"
		self.tags = [Tags.Fire, Tags.Ice, Tags.Dragon, Tags.Conjuration]
		self.level = 7
		self.max_charges = 1
		
		self.range = 5
		self.requires_los = False

		self.range = 0

		self.num_summons = 4

		example = IceWyrm()
		
		self.breath_damage = 7

		self.minion_health = example.max_hp

		self.minion_damage = example.spells[1].damage
		self.duration = example.spells[0].duration
		self.minion_range = example.spells[0].range

		self.upgrades['magic_eggs'] = (1, 4, "Magic Eggs", "Fire eggs cast your Fireball on a 3 turn cooldown, and Ice eggs cast your Icicle on a 3 turn cooldown.")
		self.add_upgrade(ScaleHarvestUpgrade())
		self.upgrades['radiant_eggs'] = (1, 5, "Radiant Eggs", "Wyrm Eggs gain a 1 damage [3_radius:radius] aura of their element type.")

	def get_description(self):
		return ("Summons [{num_summons}:num_summons] Wyrm eggs near the caster.\n"
				"Upon death, these eggs hatch into Wyrms.\n"
				"Wyrms have [{minion_health}_HP:minion_health], and regenerate 8 HP per turn.\n"
				"Each wyrm is either a [fire] or an [ice] wyrm, being immune to its own element, but taking 50% extra damage from the other.\n"
				"The wyrms have melee trample attacks dealing [{minion_damage}_physical:physical] damage and breath attacks that deal [{breath_damage}_damage:damage] of the appropriate type.\n"
				"The ice wyrm breath weapon freeze units in the affected area for [{duration}_turns:duration].\n").format(**self.fmt_dict())

	def fmt_dict(self):
		result = Spell.fmt_dict(self)
		result['breath_damage'] = result['minion_damage'] - 7
		return result


	def cast(self, x, y):
		for i in range(self.get_stat('num_summons')):
			rand_type = random.choice([FireWyrmEgg, IceWyrmEgg])
			egg = rand_type()
			if self.get_stat('magic_eggs'):
				if rand_type == FireWyrmEgg:
					grant_minion_spell(FireballSpell, egg, self.caster, cool_down=3)
				else:
					grant_minion_spell(Icicle, egg, self.caster, cool_down=3)
			
			if self.get_stat('radiant_eggs'):
				buff = DamageAuraBuff(damage=1, damage_type=Tags.Fire, radius=self.get_stat('radius', base=3))
				if rand_type == IceWyrmEgg:
					buff.damage_type = Tags.Ice
				egg.apply_buff(buff)
			
			apply_minion_bonuses(self, egg)
			self.summon(egg, radius=4, sort_dist=False)
			yield

	def get_extra_examine_tooltips(self):
		return [FireWyrmEgg(), IceWyrmEgg()] + self.spell_upgrades

from .FireballSpell import FireballSpell
from .Icicle import Icicle
from .ScaleHarvestUpgrade import ScaleHarvestUpgrade

