from .common import *

class ScepterOfSorrows(Equipment):

	def on_init(self):
		self.name = "Scepter of Sorrows"
		self.description = "Whenever an enemy takes [ice] and [dark] damage in the same turn, summon a spirit of sorrow near that enemy for 10 turns."
		self.slot = ITEM_SLOT_STAFF

		self.global_triggers[EventOnDamaged] = self.on_damaged

		self.ice_victims = set()
		self.dark_victims = set()
		self.blackice_victims = set()

	def on_advance(self):
		self.ice_victims.clear()
		self.dark_victims.clear()
		self.blackice_victims.clear()

	def on_damaged(self, evt):
		if evt.damage_type not in [Tags.Ice, Tags.Dark]:
			return

		if evt.unit in self.blackice_victims:
			return

		if not are_hostile(self.owner, evt.unit):
			return

		if evt.damage_type == Tags.Ice:
			self.ice_victims.add(evt.unit)
			if evt.unit in self.dark_victims:
				self.blackice_victims.add(evt.unit)
				self.owner.level.queue_spell(self.do_summon(evt.unit.x, evt.unit.y))
			
		if evt.damage_type == Tags.Dark:
			self.dark_victims.add(evt.unit)
			if evt.unit in self.ice_victims:
				self.blackice_victims.add(evt.unit)
				self.owner.level.queue_spell(self.do_summon(evt.unit.x, evt.unit.y))

	def monster(self):
		ghost = Ghost()
		ghost.max_hp = 4
		ghost.spells[0] = SimpleRangedAttack(damage=7, range=5, damage_type=Tags.Ice)
		ghost.name = "Sorrow Spirit"
		ghost.asset_name = "sorrow_ghost"
		ghost.resists[Tags.Ice] = 100
		return ghost

	def do_summon(self, x, y):
		
		p = self.owner.level.get_summon_point(x, y, flying=True)
		if not p:
			return

		ghost = self.monster()

		ghost.turns_to_death = 10
		self.summon(ghost, target=Point(x, y))
		
		yield

	def get_extra_examine_tooltips(self):
		return [self.monster()]

