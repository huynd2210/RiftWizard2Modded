from .common import *

class MaskOfIcyChill(Equipment):

	def on_init(self):
		self.name = "Icy Chill Mask"
		self.slot = ITEM_SLOT_HEAD
		self.description = "Whenever you cast an [ice] spell, deal 2 [ice] damage to all enemy units in line of sight of the target"
		self.owner_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		if Tags.Ice in evt.spell.tags:
			for u in self.owner.level.units[:]:
				if not self.owner.level.are_hostile(u, self.owner):
					continue
				if not self.owner.level.can_see(evt.x, evt.y, u.x, u.y):
					continue

				u.deal_damage(2, Tags.Ice, self)

