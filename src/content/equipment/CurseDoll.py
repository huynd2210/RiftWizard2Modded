from .common import *

class CurseDoll(Equipment):

	def __init__(self, name, tag, spell):
		Equipment.__init__(self)
		self.name = "%s Curse Doll" % name
		self.tag = tag
		self.spell = spell
		self.spell_name = spell().name

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.global_triggers[EventOnDeath] = self.on_death

	def get_description(self):
		return "Whenever one of your [%s] minions dies, it casts your %s on the killer." % (self.tag.name, self.spell_name)

	def on_death(self, evt):
		if are_hostile(evt.unit, self.owner):
			return

		if self.tag not in evt.unit.tags:
			return

		if evt.damage_event is None:
			return

		source = evt.damage_event.source
		if not source:
			return

		source_unit = source.owner
		if not source_unit:
			return

		s = self.spell()
		s.statholder = self.owner
		s.caster = evt.unit
		s.owner = evt.unit

		self.owner.level.act_cast(evt.unit, s, source_unit.x, source_unit.y, pay_costs=False)

