from .common import *

class AmuletOfEmeraldFlame(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.name = "Amulet of Emerald Flame"
		self.description = "For every 30 damage dealt to enemies by [enchantments:enchantment], the closest enemy takes 10 fire damage."
		self.damage = 10
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.charge = 0

	def on_damage(self, evt):
		if not are_hostile(evt.unit, self.owner):
			return

		if not evt.source:
			return

		if not isinstance(evt.source, Spell):
			return

		if Tags.Enchantment not in evt.source.tags:
			return

		self.charge += evt.damage

		while self.charge > 30:
			self.charge -= 30
			enemies = [u for u in self.owner.level.units if are_hostile(self.owner, u)]
			if enemies:
				random.shuffle(enemies)
				enemies.sort(key = lambda u: distance(u, self.owner))

				target = enemies[0]
				self.owner.level.show_path_effect(self.owner, target, Tags.Fire, minor=True)
				target.deal_damage(10, Tags.Fire, self)

