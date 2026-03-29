from .common import *

class PrinceOfRuinLike(Equipment):

	def __init__(self, name, tags):
		self.tags = tags
		Equipment.__init__(self)
		self.name = name

	def on_init(self):
		self.slot = ITEM_SLOT_AMULET
		self.global_triggers[EventOnDeath] = self.on_death
		self.damage = 9
		self.radius = 5

		dtype_str = ' or '.join(['[' + t.name + ']' for t in self.tags])
		self.description = "Whenever an enemy dies to %s damage, deal 9 damage of that type to a random enemy in line of sight of the target up to 5 tiles away." % dtype_str

	def on_death(self, evt):
		if not are_hostile(evt.unit, self.owner):
			return
		damage_event = evt.damage_event
		if damage_event and damage_event.damage_type in self.tags:
			self.owner.level.queue_spell(self.trigger(evt))

	def trigger(self, evt):
		candidates = [u for u in self.owner.level.get_units_in_ball(evt.unit, self.radius) if are_hostile(self.owner, u)]
		candidates = [u for u in candidates if self.owner.level.can_see(evt.unit.x, evt.unit.y, u.x, u.y)]

		if candidates:
			target = random.choice(candidates)
			for p in self.owner.level.get_points_in_line(evt.unit, target, find_clear=True)[1:-1]:
				self.owner.level.show_effect(p.x, p.y, evt.damage_event.damage_type)
			target.deal_damage(self.damage, evt.damage_event.damage_type, self)
		yield

