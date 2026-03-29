from .common import *

class CursePipe(Equipment):

	def __init__(self, name, buff_t, duration, num_targets, cool_down, visual_tag):
		Equipment.__init__(self)
		self.name = name
		self.slot = ITEM_SLOT_AMULET
		self.buff_t = buff_t
		self.num_targets = num_targets
		self.cool_down = cool_down
		self.cur_cooldown = 0
		self.owner_triggers[EventOnUnitAdded] = self.on_enter
		self.visual_tag = visual_tag
		self.duration = duration

		self.description = "Every %d turns, the nearest %d enemy units are afflicted with %s for %d turns.\nDoes not target units already afflicted with %s."
		self.description = self.description % (self.cool_down, self.num_targets, self.buff_t().name, self.duration, self.buff_t().name)

	def on_enter(self, evt):
		self.cur_cooldown = self.cool_down

	def on_advance(self):
		self.cur_cooldown -= 1
		if self.cur_cooldown == 0:
			targets = [u for u in self.owner.level.units if are_hostile(u, self.owner) and not u.has_buff(self.buff_t)]
			random.shuffle(targets)
			targets.sort(key=lambda u: distance(self.owner, u))
			targets = targets[:self.num_targets]
			for t in targets:
				self.owner.level.show_path_effect(self.owner, t, self.visual_tag, minor=True, inclusive=False)
				t.apply_buff(self.buff_t(), self.duration)
			self.cur_cooldown = self.cool_down

