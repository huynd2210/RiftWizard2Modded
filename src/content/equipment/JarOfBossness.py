from .common import *

class JarOfBossness(Equipment):

	def __init__(self, name, boss_type, tag=None):
		self.boss_type = boss_type
		self.tag = tag

		Equipment.__init__(self)
		self.slot = ITEM_SLOT_AMULET
		self.name = name
		
		self.owner_triggers[EventOnSpellCast] = self.on_spell_cast
		self.global_triggers[EventOnUnitAdded] = self.on_unit_added

		self.counter = 0

	def get_description(self):
		if self.tag:
			return ("Each non-%s ally you summon has a one in three chance to be %s.\n") % (self.tag.name, BossSpawns.get_boss_mod_name(self.boss_type))
		else:
			return ("Each ally you summon has a one in three chance to be %s.\n") % BossSpawns.get_boss_mod_name(self.boss_type)

	def on_spell_cast(self, evt):
		if self.tag in evt.spell.tags:
			self.counter = 1

	def on_unit_added(self, evt):

		# Dont boss the wizard2
		if evt.unit == self.owner:
			return

		if are_hostile(self.owner, evt.unit):
			return

		if random.random() > 1 / 3:
			return

		# Do not apply boss modifiers to monsters that already have them
		# Especialy not if its the same boss modifier but we dont have a good way to check that
		if evt.unit.recolor_primary:
			return

		if self.tag and self.tag in evt.unit.tags:
			return

		BossSpawns.apply_modifier(self.boss_type, evt.unit)

		for b in evt.unit.buffs:
			if not b.applied:
				# Apply unapplied buffs- these can come from boss modifiers
				b.apply(evt.unit)
				b.buff_type = BUFF_TYPE_PASSIVE

