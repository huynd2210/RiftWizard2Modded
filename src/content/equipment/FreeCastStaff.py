from .common import *

class FreeCastStaff(Equipment):

	def __init__(self, name, tag, counter_max, free_spell_class):
		
		self.tag = tag
		self.counter_max = counter_max
		self.spell = free_spell_class()
		Equipment.__init__(self)	
		self.name = name
		self.counter = 0
		
	def on_init(self):
		self.global_triggers[EventOnDamaged] = self.on_damage
		self.slot = ITEM_SLOT_STAFF

		self.description = "For every %d damage dealt to enemies with %s spells, cast %s on a random enemy" % (self.counter_max, self.tag.name, self.spell.name)

	def on_damage(self, evt):
		if not are_hostile(self.owner, evt.unit):
			return

		if not evt.source:
			return

		if not isinstance(evt.source, Spell):
			return

		if self.tag not in evt.source.tags:
			return

		self.counter += evt.damage

		self.owner.level.queue_spell(self.do_freecast(evt))

	# Queue this so that in the highly likely event that the spell kills its target the freecast isnt wasted
	def do_freecast(self, evt):
		while self.counter > self.counter_max:

			# Pick a random enemy as the target
			targets = [u for u in self.owner.level.units if are_hostile(self.owner, u)]

			if not targets:
				return

			target = random.choice(targets)

			self.spell.caster = self.owner
			self.spell.owner = self.owner
			self.owner.level.act_cast(self.owner, self.spell, target.x, target.y, pay_costs=False)
			self.counter -= self.counter_max
			yield

	def get_extra_examine_tooltips(self):
		return [self.spell]

