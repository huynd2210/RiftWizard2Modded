from Level import *

from CommonContent import *

import random


class SpiritBuff(Buff):

	def __init__(self, tag):
		Buff.__init__(self)
		self.tag = tag
 
	def on_applied(self, owner):
		self.global_triggers[EventOnSpellCast] = self.on_spell_cast

	def on_spell_cast(self, spell_cast_event):
		hp_gain = 5
		if (self.tag in spell_cast_event.spell.tags 
			and spell_cast_event.caster.is_player_controlled 
			and self.owner.level.can_see(self.owner.x, self.owner.y, spell_cast_event.x, spell_cast_event.y)):
			self.owner.max_hp += hp_gain
			self.owner.cur_hp += hp_gain
			self.owner.level.queue_spell(self.effect(spell_cast_event.x, spell_cast_event.y))


	def effect(self, x, y):
		for p in self.owner.level.get_points_in_line(Point(x, y), self.owner, find_clear=True):
			self.owner.level.flash(p.x, p.y, self.tag.color)
			yield
		self.owner.level.flash(self.owner.x, self.owner.y, Tags.Heal.color)


	def get_tooltip(self):
		return "Gain 5 max HP whenever a %s spell is cast in line of sight" % self.tag.name
