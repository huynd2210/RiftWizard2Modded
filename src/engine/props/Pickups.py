from .Prop import Prop
from Level import EventOnItemPickup

class EquipPickup(Prop):

	def __init__(self, item):
		self.item = item
		self.description = item.description
		self.name = item.name
		self.asset = item.get_asset()

	def on_player_enter(self, player):
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self.item), player)

		# Todo- by default do not swap with held item
		player.equip(self.item)
		
class ItemPickup(Prop):

	def __init__(self, item):
		self.item = item
		self.name = item.name
		self.description = item.description
		self.cost = 1

		self.asset = item.get_asset()
		

	def on_player_enter(self, player):
		if len(player.items) >= 10 and self.item.name not in [i.name for i in player.items]:
			return
		
		existing = [i for i in player.items if i.name == self.name]
		if existing:
			if player.stack_max is not None and existing[0].quantity >= player.stack_max:
				return

		player.add_item(self.item)
		self.level.remove_prop(self)
		self.level.event_manager.raise_event(EventOnItemPickup(self.item), player)
