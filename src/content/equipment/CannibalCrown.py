from .common import *

class CannibalCrown(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Cannibal Mask"
		self.description = "Whenever a [living] ally dies, a random wounded ally up to 3 tiles away receives healing equal to the dead ally's max hp."
		self.global_triggers[EventOnDeath] = self.on_death

	def on_death(self, evt):
		if are_hostile(evt.unit, self.owner):
			return

		if Tags.Living not in evt.unit.tags:
			return

		heal_targets = [u for u in self.owner.level.get_units_in_ball(evt.unit, 3) if not are_hostile(self.owner, u)]
		if not heal_targets:
			return

		target = random.choice(heal_targets)
		target.heal(evt.unit.max_hp, self)
		self.owner.level.show_path_effect(target, evt.unit, Tags.Blood, minor=True)

