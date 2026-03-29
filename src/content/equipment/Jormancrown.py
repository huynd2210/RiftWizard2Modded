from .common import *

class Jormancrown(Equipment):

	def on_init(self):
		self.name = "Jormancrown"
		self.slot = ITEM_SLOT_HEAD
		self.description = "Whenever an allied dragon dies, it spawns a two headed flametouched, stormtouched, chaos touched, or metallic snake."

		self.global_triggers[EventOnDeath] = self.on_death

	def make_snake(self):
		snake = TwoHeadedSnake()
		modifier = random.choice([BossSpawns.Metallic, BossSpawns.Flametouched, BossSpawns.Stormtouched, BossSpawns.Chaostouched])
		BossSpawns.apply_modifier(modifier, snake)
		return snake

	def on_death(self, evt):
		if are_hostile(self.owner, evt.unit):
			return

		if Tags.Dragon not in evt.unit.tags:
			return

		self.owner.level.queue_spell(self.do_summon(evt.unit))

	def do_summon(self, target):
		unit = self.make_snake()
		self.summon(unit, target=target)
		yield

