from .common import *

class HelmOfTheHost(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "Helm of the Host"
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.description = "Each turn, all allied units heal for 1 hp per 100 damage dealt to enemies by allied units."
		self.counter = 0

	def on_damage(self, evt):
		if not evt.source:
			return

		if not evt.source.owner:
			return

		if evt.damage <= 0:
			return

		if evt.source.owner == self.owner:
			return

		if are_hostile(self.owner, evt.source.owner):
			return

		self.counter += evt.damage

	def on_pre_advance(self):

		heal = self.counter // 100
		self.counter = self.counter % 100

		if heal:
			for u in self.owner.level.units:
				
				if are_hostile(self.owner, u):
					continue

				if u == self.owner:
					continue

				u.heal(heal, self)

