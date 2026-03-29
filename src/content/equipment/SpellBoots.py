from .common import *

class SpellBoots(Equipment):

	def __init__(self, name, spell, steps):
		self.spell = spell
		self.steps = steps

		Equipment.__init__(self)

		self.name = name
		self.spell_name = self.spell().name

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.counter = self.steps
		self.owner_triggers[EventOnMoved] = self.on_move

	def on_move(self, evt):
		if evt.teleport:
			return

		self.counter -= 1
		if self.counter <= 0:
			spell = self.owner.get_or_make_spell(self.spell)
			self.owner.level.act_cast(self.owner, spell, self.owner.x, self.owner.y, pay_costs=False)
			self.counter = self.steps

	def get_description(self):
		return "Every %s steps, casts your %s spell.\n%d steps until cast." % (self.steps, self.spell_name, self.counter)


