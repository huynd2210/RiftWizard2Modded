import Level as _Level
from Item import Sprite, Item
from .Prop import Prop
from Upgrade import Upgrade, Equipment
from Buff import Buff
from Spell import Spell

CURRENCY_GOLD = 0
CURRENCY_PICK = 2
CURRENCY_MAX_HP = 3

class Shop(Prop):

	def __init__(self):
		self.sprite = Sprite('$')
		self.items = []

		self.name = "Shop"
		self.description = "What wonders could be contained for sale within?"
		self.currency = CURRENCY_PICK

		# For now...
		self.asset = ['tiles', 'shrine', 'shrine_white']

	def buy(self, shopper, item):

		assert(isinstance(shopper, _Level.Unit))
		assert(item in self.items)

		self.on_buy(shopper, item)

		if isinstance(item, Item):
			shopper.add_item(item)
		elif isinstance(item, Equipment):
			shopper.equip(item)
		elif isinstance(item, Buff):
			shopper.apply_buff(item)
		elif isinstance(item, Spell):
			shopper.add_spell(item)
		else:
			assert(False)

		if self.currency == CURRENCY_PICK:
			self.level.cur_shop = None
			self.level.remove_prop(self)
			self.items = []
		elif self.currency == CURRENCY_MAX_HP:
			self.items.remove(item)
			shopper.max_hp -= item.cost
			if shopper.max_hp < shopper.cur_hp:
				shopper.cur_hp = shopper.max_hp
		else:
			self.items.remove(item)


	def on_buy(self, shopper, item):
		pass

	def can_shop(self, shopper, item):
		if item is None:
			return True
	
		if item not in self.items:
			return False

		assert(isinstance(shopper, _Level.Unit))

		if self.currency == CURRENCY_GOLD:
			return shopper.gold >= item.cost
		if self.currency == CURRENCY_PICK:
			return True
		if self.currency == CURRENCY_MAX_HP:
			return shopper.max_hp > item.cost

	def on_player_enter(self, player):
		player.level.cur_shop = self

class ShiftingShop(Shop):

	def __init__(self, get_items_func):
		self.get_items_func = get_items_func
		Shop.__init__(self)

	def on_player_enter(self, player):
		self.items = self.get_items_func()
		Shop.on_player_enter(self, player)

class ShrineShop(ShiftingShop):

	def on_buy(self, shopper, item):
		# remove any other shrine buffs on the same spell
		pre_existing = [b for b in shopper.buffs if isinstance(b, Upgrade) and b.prereq == item.prereq and b.shrine_name and b != item]
		for b in pre_existing:
			shopper.remove_buff(b)

		# TODO- summon guardian here?
