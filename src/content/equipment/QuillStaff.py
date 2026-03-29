from .common import *

class QuillStaff(Equipment):

	def on_init(self):
		self.name = "Quill Staff"
		self.slot = ITEM_SLOT_STAFF
		self.description = "Whenever a [living] ally deals damage to an enemy, if that enemy is in your line of sight, deal 8 [physical] damage to that enemy."
		self.global_triggers[EventOnDamaged] = self.on_damage

	def on_damage(self, evt):
		if not evt.source or not evt.source.owner:
			return

		if evt.source.owner == self.owner:
			return

		# living
		if Tags.Living not in evt.source.owner.tags:
			return

		# ally
		if are_hostile(self.owner, evt.source.owner):
			return

		# to an enemy
		if not are_hostile(self.owner, evt.unit):
			return

		if not self.owner.level.can_see(self.owner.x, self.owner.y, evt.unit.x, evt.unit.y):
			return

		self.owner.level.queue_spell(self.quill(evt.unit))

	def quill(self, target):
		# Dont shoot at dead targets, it slows down the game
		if not target.is_alive():
			return

		for point in Bolt(self.owner.level, self.owner, target):
			self.owner.level.projectile_effect(point.x, point.y, proj_name='physical_bolt', proj_origin=self.owner, proj_dest=target)
			yield

		target.deal_damage(8, Tags.Physical, self)

