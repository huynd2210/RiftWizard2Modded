from .common import *

class TwoElementShotRobe(Equipment):

	def __init__(self, name, tag1, tag2):
		self.tag1 = tag1
		self.tag2 = tag2
		Equipment.__init__(self)
		self.name = "Robe of %s" % name

	def on_init(self):
		self.slot = ITEM_SLOT_ROBE
		self.resists[self.tag1] = 25
		self.resists[self.tag2] = 25

		self.description = "Whenever you cast a [%s] or [%s] spell, deal 8 [%s] to a random enemy in line of sight, and 8 [%s] damage to another." % (self.tag1.name, self.tag2.name, self.tag1.name, self.tag2.name)

		# Make it global so it works with armorer tee hee
		self.global_triggers[EventOnSpellCast] = self.on_cast

	def on_cast(self, evt):
		
		if not evt.caster.is_player_controlled:
			return

		if self.tag1 not in evt.spell.tags and self.tag2 not in evt.spell.tags:
			return

		self.owner.level.queue_spell(self.bolts())

	def bolts(self):

		candidates = [u for u in self.owner.level.get_units_in_los(self.owner) if are_hostile(self.owner, u)]
		random.shuffle(candidates)

		dtypes = [self.tag1, self.tag2]
		random.shuffle(dtypes)

		for dtype in dtypes:
			
			# Translate weird tags to damage types
			if dtype == Tags.Metallic:
				dtype = Tags.Physical

			if not candidates:
				continue


			target = candidates.pop()
			self.owner.level.show_beam(self.owner, target, dtype)
			target.deal_damage(8, dtype, self)
			yield

