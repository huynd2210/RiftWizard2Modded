from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns





class WordOfChaos(Spell):

	def on_init(self):
		self.name = "Word of Chaos"
		self.damage = 45
		self.duration = 6
		self.range = 0

		self.tags = [Tags.Chaos, Tags.Word]
		self.level = 7
		self.max_charges = 1

		self.upgrades['reanimation'] = (1, 4, "Animated Chaos", "Slain units are reanimated as Chaos Spirits.")
		self.upgrades['chaos_gifts'] = (1, 4, "Infernal Gifts", "Up to [3:num_targets] random non-chaos allies get the infernal boss modifier.")
		self.upgrades['echo'] = (1, 5, "Echoing Chaos", "Auto recasts in 10 turns.")

	def get_description(self):
		return ("[Stun] each enemy for [{duration}_turns:duration] and teleport them to random tiles."
				"\nDeal [{damage}_lightning:lightning] damage to all [fire] enemies."
				"\nDeal [{damage}_fire:fire] damage to all [lightning] enemies."
				"\nEach enemy construct loses all [physical] resist and takes [{damage}_physical:physical] damage.").format(**self.fmt_dict())

	def get_impacted_tiles(self, x, y):
		return [u for u in self.owner.level.units if u != self.caster and are_hostile(u, self.caster)]

	def cast(self, x, y, is_echo=False):
		if self.get_stat('echo') and not is_echo:
			self.caster.apply_buff(EchoCast(self), 10)
		
		if self.get_stat('chaos_gifts'):
			#had to have it apply to only non-chaos units, and make Chaostouched apply the chaos tag so that it doesn't repeat units
			eligible_units = [u for u in self.caster.level.units if not are_hostile(u, self.caster) and not Tags.Chaos in u.tags and not u.is_player_controlled]
			if eligible_units:
				random.shuffle(eligible_units)
				for i in range(min(self.get_stat('num_targets', base=3), len(eligible_units))):
					eligible_units[i].Anim = None
					BossSpawns.apply_modifier(BossSpawns.Chaostouched, eligible_units[i])
		
		units = list(self.caster.level.units)
		random.shuffle(units)
		for unit in units:
			if not self.caster.level.are_hostile(self.caster, unit):
				continue

			teleport_targets = [t for t in self.caster.level.iter_tiles() if self.caster.level.can_stand(t.x, t.y, unit)]
			if not teleport_targets:
				continue

			teleport_target = random.choice(teleport_targets)
			
			self.caster.level.show_path_effect(unit, teleport_target, Tags.Chaos)

			self.caster.level.act_move(unit, teleport_target.x, teleport_target.y, teleport=True)
			unit.apply_buff(Stun(), self.get_stat('duration'))

			if Tags.Construct in unit.tags:
				unit.resists[Tags.Physical] = 0
				unit.deal_damage(self.get_stat('damage'), Tags.Physical, self)
			if Tags.Lightning in unit.tags:
				unit.deal_damage(self.get_stat('damage'), Tags.Fire, self)
			if Tags.Fire in unit.tags:
				unit.deal_damage(self.get_stat('damage'), Tags.Lightning, self)
			
			if self.get_stat('reanimation') and not unit.is_alive():
				self.summon(ChaosSpirit(), target=unit)
			yield

from .EchoCast import EchoCast

