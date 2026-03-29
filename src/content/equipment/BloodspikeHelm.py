from .common import *

class BloodspikeHelm(Equipment):

	def on_init(self):
		self.name = "Bloodspike Helm"
		self.slot = ITEM_SLOT_HEAD
		self.num_targets = 3
		self.owner_triggers[EventOnSpendHP] = self.on_spend

	def on_spend(self, evt):
		self.owner.level.queue_spell(self.fire_spikes(evt.hp))

	def fire_spikes(self, damage):
		targets = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(u, self.owner)]
		random.shuffle(targets)
		for target in targets[:self.num_targets]:
			for point in Bolt(self.owner.level, self.owner, target):
				self.owner.level.projectile_effect(point.x, point.y, proj_name='physical_bolt', proj_origin=self.owner, proj_dest=target)
			target.deal_damage(damage, Tags.Physical, self)
			yield


	def get_description(self):
		return "On spending HP to cast a [blood] spell, deal that much [physical] damage to up to 3 enemies in line of sight."


