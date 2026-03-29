from .common import *

class TricksterStaff(Equipment):

	def on_init(self):
		self.slot = ITEM_SLOT_STAFF
		self.name = "Scepter of Mischief"
		self.description = "For every 50 damage dealt to enemies by [enchantments:enchantment], summon 3 Troublers for 7 turns."
		self.tag_bonuses_pct[Tags.Enchantment]['damage'] = 25

		self.charge = 0
		self.global_triggers[EventOnDamaged] = self.on_damage

		self.minion_duration = 6

	def on_damage(self, evt):
		if not are_hostile(evt.unit, self.owner):
			return

		if not evt.source:
			return

		if not isinstance(evt.source, Spell):
			return

		if Tags.Enchantment not in evt.source.tags:
			return

		self.charge += evt.damage

		while self.charge > 50:
			for _ in range(3):
				self.charge -= 50
				troubler = Troubler()
				troubler.turns_to_death = 7
				apply_minion_bonuses(self, troubler)
				self.summon(troubler)

	def get_extra_examine_tooltips(self):
		return [Troubler()]

