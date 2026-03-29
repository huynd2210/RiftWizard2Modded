from .common import *

class DebuffDamager(Equipment):

	def __init__(self, name, debuff, damage_type):
		self.debuff = debuff
		self.damage_type = damage_type
		Equipment.__init__(self)
		self.name = name
		self.damage = 15
		self.description = "Each turn, deal %d %s damage to one random enemy currently afflicted with %s" % (self.damage, damage_type.name, debuff().name)

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET

	def on_advance(self):
		candidates = [u for u in self.owner.level.units if are_hostile(self.owner, u) and u.has_buff(self.debuff)]

		if not candidates:
			return

		target = random.choice(candidates)
		target.deal_damage(self.damage, self.damage_type, self)

