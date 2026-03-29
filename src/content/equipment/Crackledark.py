from .common import *

class Crackledark(Equipment):

	def on_init(self):
		self.name = "Crackledarkener"
		self.slot = ITEM_SLOT_STAFF
		self.num_targets = 3
		self.radius = 3
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.description = "Whenever an enemy takes [dark] damage, deal that much [lightning] damage to up to 3 units in a 3 tile burst."


	def on_damage(self, evt):
		if not are_hostile(evt.unit, self.owner):
			return

		if evt.damage_type == Tags.Dark:
			self.owner.level.queue_spell(self.send_bolts(evt.unit, evt.damage))

	def bolt(self, damage, source, target):
		for point in Bolt(self.owner.level, source, target):
			self.owner.level.show_effect(point.x, point.y, Tags.Lightning)
			yield True

		target.deal_damage(damage, Tags.Lightning, self)
		yield False

	def send_bolts(self, source, damage):

		targets = self.owner.level.get_units_in_ball(source, self.radius)
		targets = [t for t in targets if t != source and self.owner.level.can_see(t.x, t.y, source.x, source.y)]
		random.shuffle(targets)

		bolts = [self.bolt(damage, source, t) for t in targets[:self.num_targets]]

		while bolts:
			bolts = [b for b in bolts if next(b)]
			yield

