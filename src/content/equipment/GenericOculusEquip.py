from .common import *

class GenericOculusEquip(Equipment):

	def __init__(self, name, tags):
		self.tags = tags
		Equipment.__init__(self)
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.slot = ITEM_SLOT_STAFF
		self.name = "%s Oculus" % name
		self.description = "Whenever an enemy unit takes [%s] or [%s] damage, it gets -25 [%s] and [%s] resist.  This debuff does not stack." % (self.tags[0].name, self.tags[1].name, self.tags[0].name, self.tags[1].name)

	def on_damage(self, evt):
		if are_hostile(evt.unit, self.owner) and evt.damage_type in self.tags:
			for tag in self.tags:
				evt.unit.apply_buff(GenericOculusDebuff(tag))

