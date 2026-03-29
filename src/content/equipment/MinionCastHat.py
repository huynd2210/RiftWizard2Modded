from .common import *

class MinionCastHat(Equipment):

	def __init__(self, name, spell, tag):
		self.spell = spell
		self.tag = tag
		Equipment.__init__(self)
		self.name = name
	
		self.description = "Each turn, one of your %s minions instantly casts %s on a random enemy." % (self.tag.name, self.spell().name)

	def on_init(self):
		self.slot = ITEM_SLOT_HEAD

	def on_advance(self):
		# Cast the spell from one random minion that has a valid target on a random valid target
		potential_casters = [u for u in self.owner.level.units if not are_hostile(self.owner, u) and self.tag in u.tags]

		random.shuffle(potential_casters)

		for c in potential_casters:
			spell = self.spell()
			spell.statholder = self.owner
			spell.caster = c
			spell.owner = c

			def is_good_target(p):
				unit = self.owner.level.get_unit_at(p.x, p.y)
				if not unit:
					return False
				if not are_hostile(self.owner, unit):
					return False
				return spell.can_cast(p.x, p.y)

			# Problem is this gets a list of units and then we try to cast deathtouch on the unit's center which is not a valid target, only its corner is (for 3x3s)
			potential_targets = [p for p in self.owner.level.get_points_in_ball(c.x, c.y, spell.get_stat('range')) if is_good_target(p)]

			if not potential_targets:
				continue

			else:
				target = random.choice(potential_targets)
				self.owner.level.act_cast(c, spell, target.x, target.y, pay_costs=False)
				return

