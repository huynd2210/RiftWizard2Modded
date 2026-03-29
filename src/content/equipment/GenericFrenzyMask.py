from .common import *

class GenericFrenzyMask(Equipment):

	def __init__(self, tag):
		self.tag = tag
		Equipment.__init__(self)

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.name = "%s Frenzy Mask" % self.tag.name
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.bonus = 2
		self.buff_duration = 6
		self.description = "Whenever you cast a [%s] spell, your [%s] spells and skills gain [%d_damage:damage] for [%d_turns:duration]" % (self.tag.name, self.tag.name, self.bonus, self.buff_duration)

	def on_spell_cast(self, evt):
		if self.tag in evt.spell.tags:
			self.owner.apply_buff(GenericFrenzyStack(self.tag, self.bonus), duration=self.buff_duration)

