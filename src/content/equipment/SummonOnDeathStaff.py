from .common import *

class SummonOnDeathStaff(Equipment):

	def __init__(self, monster, name, monster_name=None, duration=None):
		self.monster = monster
		self.monster_name = monster_name
		Equipment.__init__(self)
		self.name = name
		self.duration = duration

		if self.duration:
			self.description += " for %d turns" % self.duration

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.global_triggers[EventOnDeath] = self.on_death

		monster_name = self.monster_name if self.monster_name else self.monster().name
		self.description = "Whenever an enemy dies, summon a %s where it was" % monster_name


	def on_death(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		# Do not raise temporary summons
		if evt.unit.turns_to_death is not None:
			return

		self.owner.level.queue_spell(self.do_summon(evt))

	def do_summon(self, evt):
		unit = self.monster()

		if self.duration:
			unit.turns_to_death = self.duration

		apply_minion_bonuses(self, unit)
		self.summon(unit, target=evt.unit)
		yield

	def get_extra_examine_tooltips(self):
		return [self.monster()]

