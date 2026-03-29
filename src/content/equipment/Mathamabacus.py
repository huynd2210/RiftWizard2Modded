from .common import *

class Mathamabacus(Equipment):

	def on_init(self):
		self.name = "Mathamabacus"
		self.slot = ITEM_SLOT_STAFF
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.owner_triggers[EventOnUnitAdded] = self.on_unit_added
		self.last_spell = None

	def get_description(self):
		desc = "Whenever you cast a spell, if your most recently cast spell was exactly one level lower, casts a random known cantrip on one random enemy in your line of sight.\n"
		if self.last_spell:
			desc += "\nLast spell level: %d" % self.last_spell.level
		return desc

	def on_spell_cast(self, evt):

		if not evt.pay_costs:
			return

		# cast a random cantrip on a random target
		if self.last_spell and evt.spell.level == self.last_spell.level + 1:	
			self.owner.level.queue_spell(self.do_freecast())

		self.last_spell = evt.spell

	def do_freecast(self):
		known_cantrips = [s for s in self.owner.spells if s.level == 1]
		targets = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(self.owner, u)]
			
		if known_cantrips and targets:
			target = random.choice(targets)
			to_cast = random.choice(known_cantrips)
			self.owner.level.act_cast(self.owner, to_cast, target.x, target.y, pay_costs=False)

		yield

	def on_unit_added(self, evt):
		self.last_spell = None

