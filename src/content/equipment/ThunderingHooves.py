from .common import *

class ThunderingHooves(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_BOOTS
		self.name = "Thundering Hooves"
		self.description = "On moving, stun all adjacent non flying enemies for 1 turn"
		self.owner_triggers[EventOnMoved] = self.on_moved

	def on_moved(self, evt):
		if evt.teleport:
			return

		for t in self.owner.level.get_adjacent_points(self.owner, filter_walkable=False):
			if (t.x, t.y) == (self.owner.x, self.owner.y):
				continue
			self.owner.level.show_effect(t.x, t.y, Tags.Physical, minor=True)
			u = self.owner.level.get_unit_at(t.x, t.y)
			if u and not u.flying:
				u.apply_buff(Stun(), 1)

