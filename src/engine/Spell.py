"""
Spell base class and stat-related helpers.

SpellUpgrade and Upgrade are defined in Level.py, which does `from Spell import *`
before defining them. Spell.__init__ references SpellUpgrade via globals(),
which works because by the time any Spell is instantiated, Level.py has
already finished loading and SpellUpgrade exists in the shared namespace.
"""
from collections import OrderedDict
import random
import os

from Geometry import Point, distance
from Color import Color
from Event import EventOnSpendHP

# ---------------------------------------------------------------------------
# Stat helpers
# ---------------------------------------------------------------------------

def is_stat_pct(stat):
	return False

stat_names = [
			'range',
			'max_charges',
			'damage', 
			'radius',
			'duration',
			'minion_duration',
			'minion_damage',
			'breath_damage',
			'minion_health',
			'minion_range',
			'heal',
			'num_targets',
			'cascade_range',
			'shields',
			'max_channel',
			'num_summons',
		]

def format_attr(attr):

	if is_stat_pct(attr):
		attr = "% " + attr

	attr = ' '.join(w.capitalize() for w in attr.replace('_', ' ').split())

	return attr


attr_explanations = {
	'minion_damage': 'damage dealt by primary attack skills'


}
def explain_attr(attr):

	if attr in attr_explanations:
		return attr_explanations[attr]
	else:
		return format_attr(attr)

# ---------------------------------------------------------------------------
# Constants referenced by Spell
# ---------------------------------------------------------------------------

RANGE_GLOBAL = 50

# ---------------------------------------------------------------------------
# Spell class
# ---------------------------------------------------------------------------

class Spell(object):

	def __init__(self):
		# By default any of these attributes can be modified by shrines buffs ect.
		# Spells can delete or add values from this list in on_init.
		self.stats = list(stat_names)

		self.spell_upgrades = []

		self._init_stats()

		self.on_init() # This must happen last or else defaults will be overwritten

		if self.range == 0:
			self.can_target_self = True

		# Record what stats actually exist on this spell
		self.stats = [s for s in self.stats if hasattr(self, s)]

		self.self_target = (self.range == 0)

		self._process_upgrades()

		self.cur_charges = self.get_stat('max_charges')

	def _init_stats(self):
		self.name = "Unnamed spell"
		self.mana_cost = 0
		self.cool_down = 0
		self.hp_cost = 0
		self.requires_los = True
		self.tags = []
		self.added_by_buff = False
		self.item = None

		self.asset = None

		self.prereqs = []
		self.level = 0
		self.description = ""
		self.caster = None
		self.owner = None
		self.statholder = None

		self.melee = False

		self.show_tt = True
		self.quick_cast = False

		self.cast_on_walls = False

		self.range = 5
		self.max_charges = 0
		self.can_target_self = False
		self.can_target_empty = True
		self.must_target_walkable = False
		self.must_target_empty = False

		# AI targest allies instead of enemies if true
		self.target_allies = False

		# AI targets random valid empty targets
		self.target_empty = False

		self.diag_range = False

		self.animate = True

		# attr, amount, max stacks, rarity
		self.upgrades = OrderedDict()

	def _process_upgrades(self):
		import Level as _Level
		for attr, val in reversed(self.upgrades.items()):
			name = None
			desc = None
			exc_class = None
			if attr not in self.stats:
				self.stats.append(attr)
			
			# Create the upgrade
			if isinstance(val, tuple):
				amt = val[0]
				level = val[1]

				if len(val) > 2:
					name = val[2]
				if len(val) > 3:
					desc = val[3]
				if len(val) > 4:
					exc_class = val[4]
			else:
				amt = val
				level = 1
			self.spell_upgrades.insert(0, _Level.SpellUpgrade(spell=self, attribute=attr, amount=amt, level=level, name=name, desc=desc, exc_class=exc_class))

	# For very complex upgrades
	def add_upgrade(self, upgrade):
		import Level as _Level
		assert(isinstance(upgrade, _Level.Upgrade))
		upgrade.prereq = self
		upgrade.tags = list(self.tags)
		self.spell_upgrades.append(upgrade)

	def modify_test_level(self, level):
		pass

	# Override with objects that will appear in the tooltip when the mouse wheel is scrolled (Summons, buffs)
	def get_extra_examine_tooltips(self):
		return self.spell_upgrades

	def fmt_dict(self):
		return {s: self.get_stat(s) for s in self.stats}

	def iter_stats(self):
		for stat in self.stats:
			yield (stat, getattr(self, stat, 0), self.get_stat(stat))


	def get_color(self):
		return self.tags[0].color if self.tags else Color(255, 255, 255)

	def get_stat(self, attr, base=None):
		statholder = self.statholder or self.caster
		
		if base is None:
			base = getattr(self, attr, 0)

		if not statholder or not statholder.buffs:
			return base

		return statholder.get_stat(base, self, attr)

	def on_init(self):
		pass

	# Returns a list of tiles that can be targeted
	def get_targetable_tiles(self):

		if self.get_stat('range') == RANGE_GLOBAL:
			return [Point(t.x, t.y) for t in self.caster.level.iter_tiles() if self.can_cast(t.x, t.y)]

		candidates = self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, self.get_stat('range'))
		if self.melee:
			candidates = self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, 1.5, diag=True)

		return [p for p in candidates if self.can_cast(p.x, p.y)]

	# Returns a list of points that will be impacted if the spell is cast here
	def get_impacted_tiles(self, x, y):
		
		# If there is a radius, default to using it
		if hasattr(self, 'radius'):
			radius = self.get_stat('radius')
		else:
			radius = 0

		if radius:
			return self.caster.level.get_points_in_ball(x, y, radius)

		else:
			return [Point(x, y)]

	def cast(self, x, y):
		yield self.cast_instant(x, y)

	# Can override this instead of cast if you want to not put yield at the end
	def cast_instant(self, x, y):
		# Assert on unimplemented spells
		assert(False)

	# Return true if we shuold shade the tile red when alt is held
	def can_threaten(self, x, y):
		# By default do corner threat if have radius else just test if can cast
		if hasattr(self, 'radius'):
			return self.can_threaten_corner(x, y, self.get_stat('radius'))
		return self.can_cast(x, y)

	def can_threaten_corner(self, x, y, radius):
		# Immediately disqualify points out of range
		if distance(Point(x, y), self.caster) > radius + self.range:
			return False

		# Immediately qualify targetable points
		if self.can_cast(x, y):
			return True

		nearby_points = self.caster.level.get_points_in_ball(x, y, radius)

		for p in nearby_points:
			# Todo- should also check path length
			if self.can_cast(p.x, p.y) and Point(x, y) in self.get_impacted_tiles(p.x, p.y):
				return True

		return False

	
	# By default, target a random targetable enemy unit
	def get_ai_target(self):
		if self.self_target:
			return self.caster if self.can_cast(self.caster.x, self.caster.y) else None

		if self.target_empty:
			return self._get_random_empty_target()

		return self._get_random_unit_target()

	def _get_random_empty_target(self):
		candidates = [p for p in self.owner.level.get_points_in_ball(self.caster.x, self.caster.y, self.get_stat('range')) if self.can_cast(p.x, p.y)]
		return random.choice(candidates) if candidates else None

	def _get_random_unit_target(self):
		targets = []
		for u in self.caster.level.units:
			for p in u.iter_occupied_points():
				if self._is_good_ai_target(p):
					targets.append(p)

		if not targets:
			return None
		
		target = random.choice(targets)
		return Point(target.x, target.y)

	def _is_good_ai_target(self, p):
		u = self.owner.level.get_unit_at(p.x, p.y)
		if not u:
			return False
		
		if bool(self.target_allies) == bool(self.caster.level.are_hostile(u, self.caster)):
			return False
		
		if hasattr(self, 'damage_type'):
			if isinstance(self.damage_type, list):
				if all(u.resists[dtype] >= 100 for dtype in self.damage_type):
					return False
			else:
				if u.resists[self.damage_type] >= 100:
					return False
		
		return self.can_cast(p.x, p.y)

	def get_corner_target(self, radius, requires_los=True):
		# Find targets possibly around corners
		# Returns the first randomly found target which will hit atleast one enemy with a splash of the given radius
		dtypes = self._get_target_dtypes()
		
		nearby_enemies = self.caster.level.get_units_in_ball(self.caster, self.range + radius)
		nearby_enemies = [u for u in nearby_enemies if self._is_hostile_and_vulnerable(u, dtypes)]

		if not nearby_enemies:
			return None

		possible_cast_points = self._get_candidate_cast_points(nearby_enemies, radius)
		random.shuffle(possible_cast_points)

		for p in possible_cast_points:
			if any(self._is_hostile_and_vulnerable(u, dtypes) and self._can_hit_target(p, u, radius) 
				   for u in self.owner.level.get_units_in_ball(p, radius)):
				return p
		return None

	def _get_target_dtypes(self):
		import Level as _Level
		if not hasattr(self, 'damage_type'):
			return []
		if isinstance(self.damage_type, _Level.Tag):
			return [self.damage_type]
		return self.damage_type

	def _is_hostile_and_vulnerable(self, unit, dtypes):
		import Level as _Level
		if not _Level.are_hostile(self.caster, unit):
			return False
		if not dtypes:
			return True
		return any(unit.resists[dtype] < 100 for dtype in dtypes)

	def _get_candidate_cast_points(self, nearby_enemies, radius):
		possible_cast_points = list(self.caster.level.get_points_in_ball(self.caster.x, self.caster.y, self.range))
		
		# Filter by proximity to enemies AND can_cast
		candidates = []
		for p in possible_cast_points:
			if not self.can_cast(p.x, p.y):
				continue
			
			for e in nearby_enemies:
				if distance(p, e, diag=False, euclidean=False) <= radius:
					candidates.append(p)
					break
		return candidates

	def _can_hit_target(self, p, u, radius):
		if distance(p, u, diag=False, euclidean=False) > radius:
			return False
		return not self.requires_los or self.caster.level.can_see(p.x, p.y, u.x, u.y)

	def can_pay_costs(self):
		
		if self.caster.is_stunned():
			return False

		# Can always cast items
		if self.item:
			return True

		# Silence prevents casting of any non melee spells
		if self.caster.is_silenced() and not self.melee:
			return False

		if self.caster.cool_downs.get(self, 0) > 0:
			return False

		if self.max_charges:
			if self.cur_charges <= 0:
				return False

		if self.hp_cost:
			if self.get_stat('hp_cost') >= self.caster.cur_hp:
				return False

		return True

	def can_copy(self, x, y):
		old_req_los = self.requires_los
		old_range = self.range

		self.requires_los = False
		self.range = RANGE_GLOBAL

		retval = self.can_cast(x, y)

		self.range = old_range
		self.requires_los = old_req_los

		return retval

	def can_cast(self, x, y):
		if not self._check_target_constraints(x, y):
			return False

		if not self._check_spatial_constraints(x, y):
			return False

		return True

	def _check_target_constraints(self, x, y):
		if (not self.can_target_self) and (self.caster.x == x and self.caster.y == y):
			return False

		if (not self.can_target_empty) and (not self.caster.level.get_unit_at(x, y)):
			return False

		if self.must_target_walkable and not self.caster.level.can_walk(x, y):
			return False

		if self.must_target_empty and self.caster.level.get_unit_at(x, y):
			return False
		
		return True

	def _check_spatial_constraints(self, x, y):
		if self.caster.is_blind() and distance(Point(x, y), self.caster, diag=True) > 1 + self.owner.radius:
			return False

		if not distance(Point(x, y), Point(self.caster.x, self.caster.y), diag=self.melee or self.diag_range) <= self.get_stat('range') + self.owner.radius:
			return False

		if self.get_stat('requires_los'):
			if not self.caster.level.can_see(self.caster.x, self.caster.y, x, y, light_walls=self.cast_on_walls):
				return False
		
		return True

	def pay_costs(self):

		if self.item:
			self.caster.remove_item(self.item)
			return

		self.caster.mana = self.caster.mana - self.get_mana_cost()
		if self.cool_down > 0:
			self.caster.cool_downs[self] = self.cool_down

		if self.max_charges:
			self.cur_charges -= 1

		if self.hp_cost:
			self.caster.cur_hp -= self.get_stat('hp_cost')
			self.caster.level.combat_log.debug("%s pays %d HP to cast %s" % (self.caster.name, self.hp_cost, self.name))
			self.caster.level.event_manager.raise_event(EventOnSpendHP(self.caster, self.get_stat('hp_cost')), self.caster)
			import Level as _Level
			self.caster.level.show_effect(self.caster.x, self.caster.y, _Level.Tags.Blood, minor = self.get_stat('hp_cost') < 11)

	def get_description(self):
		return self.description

	def get_mana_cost(self):
		# allow negative mana costs for buff book keeping, 
		#  but never actually pay or print negative numbers
		return max(0, self.mana_cost)

	def summon(self, unit, target=None, radius=5, team=None, sort_dist=True):
		if not unit.source:
			unit.source = self
		if not target:
			target = Point(self.caster.x, self.caster.y)
		return self.caster.level.summon(self.caster, unit, target, radius, team, sort_dist)

	def refund_charges(self, charges):
		self.cur_charges += charges
		self.cur_charges = min(self.cur_charges, self.get_stat('max_charges'))
