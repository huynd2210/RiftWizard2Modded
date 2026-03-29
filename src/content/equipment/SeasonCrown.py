from .common import *

class SeasonCrown(Equipment):

	def __init__(self, name, minor_summon, num_minor_summons, major_summon, num_major_summons, tag):
		self.minor_summon = minor_summon
		self.minor_summon_name = minor_summon().name
		self.num_minor_summons = num_minor_summons
		self.major_summon = major_summon
		self.major_summon_name = major_summon().name
		self.num_major_summons = num_major_summons
		Equipment.__init__(self)
		self.name = name
		self.resists[tag] = 30

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD
		self.counter = 0
		self.owner_triggers[EventOnUnitAdded] = self.on_enter
		self.description = "After 25 turns, summon %d %ss and %d %ss." % (self.num_minor_summons, self.minor_summon_name, self.num_major_summons, self.major_summon_name)

	def on_advance(self):
		self.counter += 1
		if self.counter == 25:
			for _ in range(self.num_minor_summons):
				unit = self.minor_summon()
				self.summon(unit, sort_dist=False, radius=2)
			for _ in range(self.num_major_summons):
				unit = self.major_summon()
				self.summon(unit, sort_dist=False, radius=6)

	def on_enter(self, evt):
		self.counter = 0

	def get_extra_examine_tooltips(self):
		return [self.major_summon(), self.minor_summon()]

