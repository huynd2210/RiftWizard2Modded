from collections import defaultdict, namedtuple, OrderedDict
import math
import logging
import random
import bisect
import tcod as libtcod
import time
import os

# Extracted modules
from Geometry import *
from Color import *
from Event import *
from Effect import *
from Spell import *
from Item import *

logger = None

import heapq

TEAM_PLAYER = 0
TEAM_ENEMY = 1
TEAM_PREY = 2

LAST_LEVEL = 21

# RANGE_GLOBAL moved to Spell.py


# Max advance time = 20 milliseconds
MAX_ADVANCE_TIME = .02

ITEM_SLOT_STAFF = 0
ITEM_SLOT_ROBE = 1
ITEM_SLOT_HEAD = 2
ITEM_SLOT_GLOVES = 3
ITEM_SLOT_BOOTS = 4
ITEM_SLOT_AMULET = 5

TILE_TYPE_FLOOR = 0
TILE_TYPE_WALL = 1
TILE_TYPE_CHASM = 2

visual_mode = False
def set_visual_mode(val):
	global visual_mode
	visual_mode = val

class PriorityQueue:
	def __init__(self):
		self.elements = []
	
	def empty(self):
		return len(self.elements) == 0
	
	def put(self, item, priority):
		heapq.heappush(self.elements, (priority, item))
	
	def get(self):
		return heapq.heappop(self.elements)[1]

# distance() moved to Geometry.py


def are_hostile(unit1, unit2):
	if unit1 == unit2:
		return False

	if unit1.team != unit2.team:
		return True

	# Player cannot be berserked- and we can save a trip through the buff list by short circuiting out on the player
	# (The player is a very common arg for unit1 or unit2)
	if (not unit1.is_player_controlled and unit1.has_buff(BerserkBuff)) or (not unit2.is_player_controlled and unit2.has_buff(BerserkBuff)):
		return True

	return False

# format_attr() moved to Spell.py


# attr_explanations and explain_attr() moved to Spell.py

# dot_product() moved to Geometry.py

# get_min_angle() moved to Geometry.py

# get_cast_point() moved to Geometry.py

# Event namedtuples moved to Event.py

# EventHandler moved to Event.py


class Bolt():
	# A sequencing tool for projectiles and projectile like phenomena
	def __init__(self, level, start, end, two_pass=True, find_clear=True):
		self.start = start
		self.end = end
		self.level = level
		self.two_pass = two_pass
		self.find_clear = find_clear

	def __iter__(self):
		path = self.level.get_points_in_line(self.start, self.end, two_pass=self.two_pass, find_clear=self.find_clear)

		# Skip first point
		path = path[1:]

		for point in path:
			yield point

BurstConeParams = namedtuple("BurstConeParams", "target angle")
class Burst():
	# A sequencing tool for explosions and explosion like phenomena
	def __init__(self, level, origin, radius, burst_cone_params=None, expand_diagonals=False, ignore_walls=False):
		self.level = level
		self.origin = origin
		self.radius = radius
		self.burst_cone_params = burst_cone_params

		# Auto expand diagonals in cones, they dont work otherwise.
		self.expand_diagonals = expand_diagonals if not burst_cone_params else True
		self.ignore_walls = ignore_walls


	def is_in_burst(self, p):

		dist = distance(p, self.origin)
		if dist > self.radius:
			return False



		if isinstance(self.origin, Unit):
			# Take minimum of angle with each of the occupied points of the origin monster
			angle = min(get_min_angle(o.x, 
									  o.y, 
									  self.burst_cone_params.target.x, 
									  self.burst_cone_params.target.y, 
									  p.x, 
									  p.y) for o in self.origin.iter_occupied_points())

		else:
			angle = abs(get_min_angle(self.origin.x, 
								  self.origin.y, 
								  self.burst_cone_params.target.x, 
								  self.burst_cone_params.target.y, 
								  p.x, 
								  p.y)) 

		return angle <= self.burst_cone_params.angle

	def __iter__(self):

		# Start with the origin point, or, with all the points of the origin unit
		last_stage = set([self.origin])

		if isinstance(self.origin, Unit):
			last_stage = [u for u in self.origin.iter_occupied_points()]

		already_exploded = set(last_stage)

		if not self.burst_cone_params:
			yield last_stage

		for i in range(self.radius):
			next_stage = set()

			for point in last_stage:
				ball_radius = 1.5 if self.expand_diagonals else 1.1
				next_stage.update(self.level.get_points_in_ball(point.x, point.y, ball_radius, diag=self.expand_diagonals))

			# Remove already explored points from the next stage
			next_stage.difference_update(already_exploded)

			# Remove walls in non wall ignoring bursts
			if not self.ignore_walls:
				next_stage = [p for p in next_stage if self.level.tiles[p.x][p.y].can_see]

			if self.burst_cone_params is not None:
				next_stage = [p for p in next_stage if self.is_in_burst(p)]

			already_exploded.update(next_stage)
			yield next_stage
			last_stage = next_stage

# Color, tween, tween_color, random_color moved to Color.py
# Color constants moved to Color.py

# Sprite class moved to Item.py


# Effect class moved to Effect.py


# Cloud class moved to Effect.py

# is_stat_pct() moved to Spell.py

# stat_names moved to Spell.py

# Spell class moved to Spell.py


# Action namedtuples moved to Item.py

# Item class moved to Item.py

from Buff import *
from Upgrade import *

from Unit import *

TILE_FLOOR = 0
TILE_WALL = 1
TILE_CHASM = 2

CHAR_FLOOR_CROSS = 197
CHAR_FLOOR_HORIZONTAL = 196
CHAR_FLOOR_VERTICAL = 179

CHAR_FLOOR_T_RIGHT = 195
CHAR_FLOOR_T_DOWN = 194
CHAR_FLOOR_T_UP = 193
CHAR_FLOOR_T_LEFT = 180

CHAR_FLOOR_UR = 192 
CHAR_FLOOR_LL = 191 
CHAR_FLOOR_LR = 218 
CHAR_FLOOR_UL = 217

CHAR_SMALL_DOT = 250

CHAR_WALL_CROSS = 206
CHAR_WALL_HORIZONTAL = 205
CHAR_WALL_VERTICAL = 186

CHAR_WALL_T_RIGHT = 204
CHAR_WALL_T_DOWN = 203
CHAR_WALL_T_LEFT = 185
CHAR_WALL_T_UP = 202

CHAR_WALL_UL = 188
CHAR_WALL_LL = 187
CHAR_WALL_UR = 200
CHAR_WALL_LR = 201 

class Tile(object):
	def __init__(self, char='*', color=Color(255, 0, 125), can_walk=True, x=0, y=0, level=None):
		self.sprite = Sprite(char, color)
		self.sprite_override = None
		self.can_walk = can_walk
		self.can_see = True
		self.can_fly = True
		self.unit = None
		self.prop = None
		self.cloud = None
		self.name = "Tile"
		self.description = "Tile"
		self.x = x
		self.y = y
		self.is_chasm = False
		self.level = level
		self.sprites = None
		self.star = None
		self.tileset = 'glass'
		self.water = None

	def __reduce__(self):
		self.star = None
		self.sprites = None
		return object.__reduce__(self)

	def is_floor(self):
		return self.can_walk

	def is_wall(self):
		return not self.can_see

	def is_outer_wall(self):
		return self.is_wall() and not self.is_inner_wall()

	def is_inner_wall(self):
		if not self.is_wall():
			return False

		neighbors = list(self.level.get_points_in_rect(self.x-1, self.y-1, self.x+1, self.y+1))
		# Edge tiles are not inner walls
		if len(neighbors) != 9:
			return False
		return all(self.level.tiles[p.x][p.y].is_wall() for p in neighbors)

	def is_inner_floor(self):
		return self.is_floor() and not self.is_outer_floor()

	def is_outer_floor(self):
		if not self.is_floor():
			return False
		neighbors = self.level.get_points_in_ball(self.x, self.y, 1.5)
		# Edge tiles are not inner floors
		return any(self.level.tiles[p.x][p.y].is_chasm for p in neighbors)

	def calc_glyph(self, cascade=True):
		return

		level = self.level
		global visual_mode
		if visual_mode:
			self.sprites = None
			if cascade:
				for p in [Point(self.x, self.y + 1),
						  Point(self.x, self.y - 1),
						  Point(self.x - 1, self.y),
						  Point(self.x + 1, self.y)]:
					if not level.is_point_in_bounds(p):
						continue
					level.tiles[p.x][p.y].sprites = None
			return False

		if self.is_floor():
			self.sprite.char = chr(0)

			above = level.tiles[self.x][self.y - 1].is_outer_floor() if level.is_point_in_bounds(Point(self.x, self.y - 1)) else False
			below = level.tiles[self.x][self.y + 1].is_outer_floor() if level.is_point_in_bounds(Point(self.x, self.y + 1)) else False
			right = level.tiles[self.x + 1][self.y].is_outer_floor() if level.is_point_in_bounds(Point(self.x + 1, self.y)) else False
			left = level.tiles[self.x - 1][self.y].is_outer_floor() if level.is_point_in_bounds(Point(self.x - 1, self.y)) else False

			# If only one floor neighbor use wall neighbors
			if len([x for x in [above, below, right, left] if x]) == 1:
				above |= not level.is_point_in_bounds(Point(self.x, self.y - 1)) or level.tiles[self.x][self.y - 1].is_wall()
				below |= not level.is_point_in_bounds(Point(self.x, self.y + 1)) or level.tiles[self.x][self.y + 1].is_wall()
				right |= not level.is_point_in_bounds(Point(self.x + 1, self.y)) or level.tiles[self.x + 1][self.y].is_wall()
				left |= not level.is_point_in_bounds(Point(self.x - 1, self.y)) or level.tiles[self.x - 1][self.y].is_wall()


			# No neighbors: use a dot
			if self.is_inner_floor():
				self.sprite.char = CHAR_SMALL_DOT
			# All neighbors: Use a cross
			elif above and below and left and right:
				self.sprite.char = CHAR_FLOOR_CROSS
			# Left or right neighbor but no top or bottom neighbor: horizontal line
			elif not above and not below and (left or right):
				self.sprite.char = CHAR_FLOOR_HORIZONTAL
			# Above orbelow neighbor but no left or right: vertical line
			elif not left and not right and (above or below):
				self.sprite.char = CHAR_FLOOR_VERTICAL
			# 4 corners
			elif above and right and not left and not below:
				self.sprite.char = CHAR_FLOOR_UR
			elif right and below and not above and not left:
				self.sprite.char = CHAR_FLOOR_LR
			elif below and left and not above and not right:
				self.sprite.char = CHAR_FLOOR_LL
			elif left and above and not below and not right:
				self.sprite.char = CHAR_FLOOR_UL
			# T connectors
			elif above and right and left and not below:
				self.sprite.char = CHAR_FLOOR_T_UP
			elif above and right and below and not left:
				self.sprite.char = CHAR_FLOOR_T_RIGHT
			elif right and below and left and not above:
				self.sprite.char = CHAR_FLOOR_T_DOWN
			elif below and above and left and not right:
				self.sprite.char = CHAR_FLOOR_T_LEFT

			if self.is_inner_floor():
				self.sprite.char = CHAR_SMALL_DOT
			
			self.sprite.color = Color(190, 190, 190)

		elif self.is_wall():
			above = level.tiles[self.x][self.y - 1].is_outer_wall() if level.is_point_in_bounds(Point(self.x, self.y - 1)) else False
			below = level.tiles[self.x][self.y + 1].is_outer_wall() if level.is_point_in_bounds(Point(self.x, self.y + 1)) else False
			right = level.tiles[self.x + 1][self.y].is_outer_wall() if level.is_point_in_bounds(Point(self.x + 1, self.y)) else False
			left = level.tiles[self.x - 1][self.y].is_outer_wall() if level.is_point_in_bounds(Point(self.x - 1, self.y)) else False
			self.sprite.color = Color(135, 135, 135)
			# No neighbors: use a cross
			if self.is_inner_wall():
				self.sprite.char = (chr(176))				
			elif not above and not below and not right and not left:
				self.sprite.char = CHAR_WALL_CROSS
			# All neighbors: Use a cross
			elif above and below and left and right:
				self.sprite.char = CHAR_WALL_CROSS
			# Left or right neighbor but no top or bottom neighbor: horizontal line
			elif not above and not below and (left or right):
				self.sprite.char = CHAR_WALL_HORIZONTAL
			# Above orbelow neighbor but no left or right: vertical line
			elif not left and not right and (above or below):
				self.sprite.char = CHAR_WALL_VERTICAL
			# 4 corners
			elif above and right and not left and not below:
				self.sprite.char = CHAR_WALL_UR
			elif right and below and not above and not left:
				self.sprite.char = CHAR_WALL_LR
			elif below and left and not above and not right:
				self.sprite.char = CHAR_WALL_LL
			elif left and above and not below and not right:
				self.sprite.char = CHAR_WALL_UL
			# T connectors
			elif above and right and left and not below:
				self.sprite.char = CHAR_WALL_T_UP
			elif above and right and below and not left:
				self.sprite.char = CHAR_WALL_T_RIGHT
			elif right and below and left and not above:
				self.sprite.char = CHAR_WALL_T_DOWN
			elif below and above and left and not right:
				self.sprite.char = CHAR_WALL_T_LEFT

			self.sprite.char = chr(219)
			shade = random.randint(80, 160)
			self.sprite.color = Color(shade, shade, shade)

		elif self.is_chasm:
			self.sprite.char = chr(0)

		if cascade:
			for p in [Point(self.x, self.y + 1),
					  Point(self.x, self.y - 1),
					  Point(self.x - 1, self.y),
					  Point(self.x + 1, self.y)]:
				if not level.is_point_in_bounds(p):
					continue
				level.tiles[p.x][p.y].calc_glyph(cascade=False)

from Prop import *

class Level(object):
	def __init__(self, w, h):
		self.width = w
		self.height = h

		self.size = self.width
		
		self.tiles = [[Tile(char='A', color=Color(50, 128, 50), x=j, y=i, level=self) for i in range(h)] for j in range(w)]
		self.effects = []
		self.units = []
		self.props = []
		self.active_spells = []
		self.clouds = []

		self.cur_obj = None
		self.turns = self.iter_frame()

		self.cur_portal = None

		self.is_awaiting_input = False
		self.requested_action = None

		self.player_unit = None
		self.event_manager = EventHandler()

		self.cur_shop = None
		self.cur_chatter = None
		self.gen_params = None

		self.chasm_anims = StarrySkyChasms(self)
		self.tcod_map = None

		self.frame_start_time = time.time()

		self.level_id = random.randint(0, 100000)

		self.spell_counts = defaultdict(lambda: 0)
		self.item_counts = defaultdict(lambda: 0)

		self.damage_taken_sources = defaultdict(lambda: 0)
		self.damage_dealt_sources = defaultdict(lambda: 0)

		self.turn_no = 0

		self.fov = libtcod.FOV_PERMISSIVE(8)
		self.turn_log_handler = None

		self.combat_log = logging.getLogger("damage")
		self.combat_log.setLevel(logging.DEBUG)
		self.combat_log.propagate = False

		self.logdir = None
		self.level_no = 0

		self.turn_summary = TurnSummary()
		self.brush_tileset = None

	def __getstate__(self):
		state = self.__dict__.copy()
		state["effects"] = []
		state["active_spells"] = []
		state["turns"] = None
		state["tcod_map"] = None
		state["combat_log"] = None
		state["turn_log_handler"] = None
		return state

	def setup_logging(self, logdir, level_num):

		self.combat_log = logging.getLogger("damage")
		self.combat_log.setLevel(logging.DEBUG)
		self.combat_log.propagate = False

		self.logdir = logdir
		self.level_no = level_num
		# Clear handlers if they exist
		for h in list(self.combat_log.handlers):
			self.combat_log.removeHandler(h)

		self.combat_log.addHandler(logging.FileHandler(os.path.join(self.logdir if self.logdir else '.', 'combat_log.txt'), mode='a'))
		#print(self.turn_no)
		#if self.turn_no:
		#	self.next_log_turn()

		# Set up logging for any already unlocked portals- prevents weird crash causing states when reloading a finished level
		for p in self.props:
			if not isinstance(p, Portal):
				continue
			if p.level_gen_params.level:
				p.level_gen_params.level.setup_logging(logdir, level_num+1)

	def next_log_turn(self):
		if self.turn_log_handler:
			self.combat_log.removeHandler(self.turn_log_handler)

		# Do not make split logs for levels that do not have a log dir- ie, unit tests
		if self.logdir and self.logdir != ".":

			turn_file = os.path.join(self.logdir, str(self.level_no), 'combat_log.%d.txt' % self.turn_no)
			dirname = os.path.dirname(turn_file)
			if not os.path.exists(dirname):
				os.makedirs(dirname)

			self.turn_log_handler = logging.FileHandler(turn_file)
			self.combat_log.addHandler(self.turn_log_handler)

	def calc_glyphs(self):
		for t in self.iter_tiles():
			t.calc_glyph(cascade=False)

	def can_move(self, unit, x, y, teleport=False, force_swap=False):
		if not teleport and distance(Point(unit.x, unit.y), Point(x, y), diag=True) > 1.5:
			return False

		if not self.is_point_in_bounds(Point(x, y)):
			return False

		if not self.can_stand(x, y, unit, check_unit=False):
			return False

		# Big units can only move to completely clear tiles- they have no chance of swapping units
		if unit.radius:
			if not self.can_stand(x, y, unit, check_unit=True):
				return False

		# Blockers can be swapped unless they are large or stationary or cannot stand on the tile they are being swapped to
		blocker = self.tiles[x][y].unit
		
		# Big units should not block themselves of course
		if blocker == unit:
			blocker = None

		if blocker is not None:

			# big units cannot swap or be swapped
			if unit.radius > 0 or blocker.radius > 0:
				return False

			# Do not non flying units onto chasms
			if not self.can_stand(unit.x, unit.y, blocker, check_unit=False):
				return False

			# Do not force walkers onto chasms
			if not blocker.flying and not self.tiles[x][y].can_walk:
				return False

			# Check additional conditions if the swap is not forced, aka is from a move command not a spell:
			if not force_swap:

				# Only coward units and players can do non forced swap movement
				if not unit.is_fleeing() and not unit.is_player_controlled:
					return False

				# Enemies can only swap via spells
				if are_hostile(unit, blocker):
					return False

				# Nothing can swap the player except magic
				if blocker.is_player_controlled:
					return False

				# Nothing can swap stationary units except magic
				if blocker.stationary:
					return False

		return True

	def set_order_move(self, x, y):
		self.requested_action = MoveAction(x, y)
		self.is_awaiting_input = False
		self.cur_chatter = None

	def set_order_cast(self, spell, x, y):
		self.requested_action = CastAction(spell, x, y)
		self.is_awaiting_input = False
		self.cur_chatter = None

	def set_order_pass(self):
		self.requested_action = PassAction()
		self.is_awaiting_input = False
		self.cur_chatter = None

	def act_move(self, unit, x, y, teleport=False, leap=False, force_swap=False):
		# Do nothing if something tries to move a dead unit- a spell or buff for instance
		if not unit.is_alive():
			return

		assert(isinstance(unit, Unit))
		
		if not leap:
			assert(self.can_move(unit, x, y, teleport=teleport, force_swap=force_swap))

		assert(unit.is_alive())

		if unit.is_player_controlled:
			prop = self.tiles[unit.x][unit.y].prop
			if prop:
				prop.on_player_exit(unit)

		# flip sprite if needed
		if x < unit.x:
			unit.sprite.face_left = True
		if x > unit.x:
			unit.sprite.face_left = False

		# allow swaps
		swapper = self.tiles[x][y].unit
		if swapper == unit:
			swapper = None

		oldx = unit.x
		oldy = unit.y

		# Clear previously occupied tiles
		for i in range(-unit.radius, unit.radius+1):
			for j in range(-unit.radius, unit.radius+1):
				self.tiles[unit.x+i][unit.y+j].unit = None

		unit.x = x
		unit.y = y

		# Poit occupied tiles to unit
		for i in range(-unit.radius, unit.radius+1):
			for j in range(-unit.radius, unit.radius+1):
				self.tiles[x+i][y+j].unit = unit

		# Execute burrow
		if unit.burrowing:
			for occ in unit.iter_occupied_points():
				if self.tiles[occ.x][occ.y].is_wall():
					self.make_floor(occ.x, occ.y)
					self.show_effect(occ.x, occ.y, Tags.Physical)

		# allow swaps
		if swapper:
			self.tiles[oldx][oldy].unit = swapper
			swapper.x = oldx
			swapper.y = oldy
			self.event_manager.raise_event(EventOnMoved(unit, oldx, oldy, teleport=False), swapper)			

			# Fix perma circle on swap
			if swapper.is_player_controlled:
				prop = self.tiles[swapper.x][swapper.y].prop
				if prop:
					prop.on_player_exit(swapper)


		self.event_manager.raise_event(EventOnMoved(unit, x, y, teleport=teleport), unit)

		
		prop = self.tiles[x][y].prop
		if prop:
			if unit.is_player_controlled:
				prop.on_player_enter(unit)
			prop.on_unit_enter(unit)

		cloud = self.tiles[x][y].cloud
		if cloud:
			cloud.on_unit_enter(unit)
		
	def act_cast(self, unit, spell, x, y, pay_costs=True, queue=True):		
		assert(isinstance(unit, Unit)), "caster is not of type unit, is %s" % type(unit)

		if unit.is_player_controlled:
			if spell.item:
				self.item_counts[spell.name] += 1
			else:
				self.spell_counts[spell.name] += 1

		if self.player_unit:
			unit_color = 'wizard' if unit.is_player_controlled else 'ally' if not are_hostile(unit, self.player_unit) else 'enemy'
		else:
			unit_color = 'enemy'
		self.combat_log.debug("[%s:%s] uses %s" % (unit.name.replace(' ', '_'), unit_color, spell.name))

		# flip sprite if needed
		if x < unit.x:
			unit.sprite.face_left = True
		if x > unit.x:
			unit.sprite.face_left = False

		if pay_costs:
			assert(spell.can_cast(x, y)), "%s trying to cast spell %s on untargetable tile %d, %d" % (unit.name, spell.name, x, y)
			assert(spell.can_pay_costs()), "%s trying to cast spell %s, but cannot pay costs" % (unit.name, spell.name)

		if pay_costs:
			spell.pay_costs()
		
		
		# If we want to queue the spell, queue it.  Else return the generator so the calling spell can iterate over it.
		if queue:
			self.queue_spell(spell.cast(x, y))
			rval = None
		else:
			rval = spell.cast(x, y)

		if not spell.item:
			self.event_manager.raise_event(EventOnSpellCast(spell, unit, x, y, pay_costs), unit)
		if spell.item:
			self.event_manager.raise_event(EventOnItemUsed(unit, spell.item), unit)

		return rval

	def act_shop(self, unit, item):

		if item is None:
			self.cur_shop = None
			return

		assert(isinstance(unit, Unit))
		assert(self.cur_shop)

		self.cur_shop.buy(unit, item)

	def can_stand(self, x, y, unit, check_unit=True):
		assert(isinstance(unit, Unit))

		# Use a weird loop format to avoid heap allocating range objects since can_stand is called *constantly*
		i = -unit.radius

		chasms = 0

		while i <= unit.radius:
			j = -unit.radius
			while j <= unit.radius:

				cur_x = x + i
				cur_y = y + j

				if not self.is_coord_in_bounds(cur_x, cur_y):
					return False

				if check_unit and self.get_unit_at(cur_x, cur_y) not in [None, unit]:
					return False

				# Only flyers can go over chasms
				tile = self.tiles[cur_x][cur_y]
				if tile.is_chasm and not unit.flying:
					chasms += 1

				# Only burrowers can go through walls
				if tile.is_wall() and not unit.burrowing:
					if not self.tiles[cur_x][cur_y].can_fly:
						return False

				j += 1
			i += 1

		total_sq_occupied = (1 + 2*unit.radius) * (1 + 2*unit.radius) 
		if not unit.flying and chasms > total_sq_occupied / 2.0:
			return False

		return True

	def can_walk(self, x, y, check_unit=False):

		if not self.is_point_in_bounds(Point(x, y)):
			return False

		if check_unit:
			if self.get_unit_at(x, y) is not None:
				return False

		return self.tiles[x][y].can_walk

	def find_path(self, start, target, pather, pythonize=False, cosmetic=False, unit_penalty=4):
		
		# Early out if the pather is surrounded by units and walls
		# If the unit cannot move, we dont care how it should move
		# Do not do this for cosmetic paths- they can step over units, and are infrequently called anyways
		if not cosmetic and unit_penalty != 0:
			boxed_in = True
			for p in self.get_adjacent_points(start, filter_walkable=False):
				if self.can_stand(p.x, p.y, pather):
					boxed_in = False
					break

			if boxed_in:
				return None

		def path_func(xFrom, yFrom, xTo, yTo, userData):
			# If the previous point is basically 'arrived', we dont need to check further points.
			if pather.radius:
				if distance(Point(xFrom, yFrom), target, diag=True) <= pather.radius + 1:
					return 0.5

			if not self.can_stand(xTo, yTo, pather, check_unit=False):
				return False

			# By default, all traversable tiles have cost 1.
			# But various things can penalize this- units in the way, props on the ground
			cost = 1.0


			for i in range(-pather.radius, pather.radius+1):
				for j in range(-pather.radius, pather.radius+1):

					tile = self.tiles[xTo+i][yTo+j]
					blocker_unit = tile.unit if tile.unit != pather else None
			
					if blocker_unit:
						if blocker_unit.stationary:
							cost += 12.5 * unit_penalty
						else:
							cost += unit_penalty
					if not blocker_unit:
						if tile.prop:
							# player pathing avoids props unless prop is the target
							if (isinstance(tile.prop, Portal) or isinstance(tile.prop, Shop)) and pythonize and not (xTo == target.x and yTo == target.y):
								return False
							# creatuers slight preference to avoid props
							cost += 0.1
			return cost

		path = libtcod.path_new_using_function(self.width, self.height, path_func)
		libtcod.path_compute(path, start.x, start.y, target.x, target.y)
		if pythonize:
			ppath = []
			for i in range(libtcod.path_size(path)):
				x, y = libtcod.path_get(path, i)
				ppath.append(Point(x, y))
			libtcod.path_delete(path)
			return ppath
		return path

	def advance(self, full_turn=False):
		#self.advance_effects()
		self.frame_start_time = time.time()
		self.frame_units_moved = 0
		if not self.turns:
			self.turns = self.iter_frame()
		
		if not full_turn:
			next(self.turns)
		else:
			i = 0
			while not next(self.turns):
				# Limit to 5000 iterations
				i += 1
				assert(i < 5000)

	def advance_effects(self, advance=True):
		if self.effects:
			if advance:
				for effect in self.effects:
					effect.advance()

			# Cull expired effects
			self.effects = [fx for fx in self.effects if fx.frames_left > 0]
			advanced_effects = True

		#for tile in self.iter_tiles():
		#	tile.advance_cosmetic()
		if self.chasm_anims:
			self.chasm_anims.advance()

	def advance_spells(self):
		if not self.active_spells:
			return

		# gather all spells at beginning of queue with same code
		to_advance = []
		for s in self.active_spells:
			if s.gi_code == self.active_spells[0].gi_code:
				to_advance.append(s)

		for s in to_advance:
			stopped = next(s, "Stopped")
			if stopped == "Stopped":
				self.active_spells.remove(s)

	def can_advance_spells(self):
		return len(self.active_spells) > 0

	def get_next_unit(self):
		return 

	def iter_frame(self, mark_turn_end=False):

		while self.can_advance_spells():
			yield self.advance_spells()

		# An iterator representing the order of turns for all game objects
		while True:

			# Yield once per iteration if there are no units to prevent infinite loop
			if not self.units:
				yield

			self.turn_no += 1

			if any(u.team != TEAM_PLAYER for u in self.units):
				self.next_log_turn()
				self.combat_log.debug("Level %d, Turn %d begins." % (self.level_no, self.turn_no))

			# Cache unit list here to enforce summoning delay
			turn_units = list(self.units)
			for is_player_turn in [True, False]:
				clouds = [cloud for cloud in self.clouds if cloud.owner.is_player_controlled == is_player_turn]
				if clouds:
					for cloud in clouds:
						if cloud.is_alive:
							cloud.advance()
					while self.can_advance_spells():
						yield self.advance_spells()

				units = [unit for unit in turn_units if unit.is_player_controlled == is_player_turn]
				random.shuffle(units)

				for unit in units:
					if not unit.is_alive():
						continue

					unit.pre_advance()

					finished_advance = False
					while not finished_advance:
						if unit.is_player_controlled and not unit.is_stunned() and not self.requested_action:
							self.is_awaiting_input = True
							yield
						
						# Yield for 1 frame if stunned to prevent jarring time skip
						if unit.is_player_controlled and unit.is_stunned():
							yield

						# Clear turn summary as soon as player chooses an action, before it is executed
						# But group all things happening during stuns together
						if unit.is_player_controlled and not unit.is_stunned():
							self.turn_summary.clear()

						finished_advance = unit.advance()

						#yield
						while self.can_advance_spells():
							yield self.advance_spells()

					# Advance buffs after advancing spells
					unit.advance_buffs()

					while self.can_advance_spells():
						yield self.advance_spells()

					self.frame_units_moved += 1
					
					# Yield if the current advance frame is aboive the advance time budget
					if time.time() - self.frame_start_time > MAX_ADVANCE_TIME:
						yield

			# Advance all props similtaneously
			for prop in list(self.props):
				prop.advance()

			# In the unlikely event that that created effects, advance them
			while self.can_advance_spells():
				yield self.advance_spells()

			if not visual_mode:
				yield True


	def get_unit_at(self, x, y):
		if not self.is_point_in_bounds(Point(x, y)):
			return None
		return self.tiles[x][y].unit

	def get_connected_group_from_point(self, x, y, avoid_tags=[], required_tags=[], ignored_units=[], check_hostile=None, check_friendly=None, num_targets=-1):
		#Avoid Tags: If a unit has these tags, it will be ignored.
		#Required Tags: If a unit does not have these tags, it will be ignored.
		#Ignored Units: Add units you want to be ignored, e.g. the player.
		#Check Hostile: Only add units hostile to the given unit.
		candidates = set([Point(x, y)])
		unit_group = set()

		while candidates:
			candidate = candidates.pop()
			unit = self.get_unit_at(candidate.x, candidate.y)
			if unit and unit not in unit_group:

				skip = False

				if unit in ignored_units:
					continue

				for tag in required_tags:
					if not tag in unit.tags:
						skip = True

				for tag in avoid_tags:
					if tag in unit.tags:
						skip = True

				if skip:
					continue

				if check_hostile and not are_hostile(check_hostile, unit):
					continue

				if check_friendly and are_hostile(check_friendly, unit):
					continue

				if num_targets > -1 and len(unit_group) >= num_targets:
					break

				unit_group.add(unit)

				for p in self.get_adjacent_points(Point(unit.x, unit.y), filter_walkable=False):
					candidates.add(p)

		return list(unit_group)

	def get_summon_point(self, x, y, radius_limit=5, sort_dist=True, flying=False, diag=False):
		options = list(self.get_points_in_ball(x, y, radius_limit, diag=diag))
		random.shuffle(options)

		if sort_dist:
			options.sort(key=lambda p: distance(p, Point(x, y)))

		for o in options:
			tile = self.tiles[o.x][o.y]
			if not flying:
				if not tile.can_walk:
					continue
			else:
				if not tile.can_fly:
					continue
			if self.get_unit_at(o.x, o.y):
				continue
			return o

		return None

	def get_drop_point(self, x, y, radius_limit=5):
		options = list(self.get_points_in_ball(x, y, radius_limit))
		random.shuffle(options)
		options.sort(key=lambda p: distance(p, Point(x, y)))
		for o in options:
			if self.can_walk(o.x, o.y) and self.tiles[o.x][o.y].prop is None:
				return o
		return None

	def iter_tiles(self):
		for i in range(len(self.tiles)):
			for j in range(len(self.tiles[i])):
				yield self.tiles[i][j]

	def is_point_in_bounds(self, point):
		return point.x >= 0 and point.x < self.width and point.y >= 0 and point.y < self.height

	def is_coord_in_bounds(self, x, y):
		return x >= 0 and x < self.width and y >= 0 and y < self.height


	def get_points_in_rect(self, xmin, ymin, xmax, ymax):
		xmin = max(xmin,0)
		xmax = min(xmax+1,self.width)
		ymin = max(ymin,0)
		ymax = min(ymax+1,self.height)
		
		for x in range(xmin, xmax):
			for y in range(ymin, ymax):
				yield Point(x, y)

	def get_adjacent_points(self, point, filter_walkable=True, check_unit=False):
		adjacent = (p for p in self.get_points_in_rect(point.x - 1, point.y - 1, point.x + 1, point.y + 1) if p != point)
		if filter_walkable:
			return (p for p in adjacent if self.can_walk(p.x, p.y, check_unit=check_unit))
		else:
			return adjacent

	def get_tiles_in_ball(self, x, y, radius):
		return [self.tiles[p.x][p.y] for p in self.get_points_in_ball(x, y, radius)]

	def get_points_in_ball(self, x, y, radius, diag=False):
		rounded_radius = int(math.ceil(radius))
		for (cur_x, cur_y) in self.get_points_in_rect(x - rounded_radius, y - rounded_radius, x + rounded_radius, y + rounded_radius):
			if distance(Point(cur_x, cur_y), Point(x, y), diag=diag) <= radius:
				yield Point(cur_x, cur_y)

	def adjust_beam(self, points):

		for i in range(1, len(points)-1):
			pre = points[i-1]
			cur = points[i]
			nex = points[i+1]

			# Do not adjust points along straight line segments
			if pre.x == nex.x or pre.y == nex.y:
				continue

			# Do not adjust points outside of the map.
			if not self.is_point_in_bounds(cur):
				continue

			# No blocker?  ok cool
			#if self.tiles[cur.x][cur.y].can_see:
			#	continue
			if self.can_see(points[0].x, points[0].y, cur.x, cur.y):
				continue

			opts = self.get_points_in_rect(cur.x-1, cur.y-1, cur.x+1, cur.y+1)
			better_opt = None
			for opt in opts:
				if opt == cur:
					continue
				if not self.tiles[opt.x][opt.y].can_see:
					continue
				if distance(opt, nex) <= 1.5 and distance(opt, pre) <= 1.5:
					better_opt = opt
					break
			if better_opt:
				points[i] = better_opt

	# Returns all points on the line going through dest perpendicular to origin
	def get_perpendicular_line(self, origin, dest, length=99):

		results = set([dest])
		
		if origin == dest:
			return results

		# reverse the slope
		dy = dest.x - origin.x
		dx = dest.y - origin.y

		longer_len = max(abs(dy), abs(dx))
		if longer_len:
			dx /= longer_len
			dy /= -longer_len
		# Default to a flat line if origin = dest
		else:
			dx = 1
			dy = 0

		line_start = Point(round(dest.x + length * dx), round(dest.y + length * dy))
		line_end = Point(round(dest.x - length * dx), round(dest.y - length * dy))
		return [p for p in self.get_points_in_line(line_start, line_end, two_pass=False) if self.is_point_in_bounds(p)]
		
	def show_beam(self, start, end, dtype, minor=True, inclusive=False):

		points = self.get_points_in_line(start, end)
		if not inclusive:
			points = points[1:-1]

		for p in points:
			self.show_effect(p.x, p.y, dtype, minor=minor)

	def get_points_in_line(self, start, end, two_pass=True, find_clear=False, no_diag=False, prng=random):
		steep = abs(end.y - start.y) > abs(end.x - start.x);

		# Orient the line so that it is going left to right with slope between 1 and -1
		if steep:
			start = Point(start.y, start.x)
			end = Point(end.y, end.x)

		reverse = False
		if start.x > end.x:
			reverse = True

			swap_temp = end
			end = start
			start = swap_temp

		dx = end.x - start.x
		dy = abs(end.y - start.y)
		
		if not find_clear:
			starting_err_vals = [dx / 2.0]
		else:
			starting_err_vals = list(range(dx+1))
			starting_err_vals = sorted(starting_err_vals, key=lambda v: abs(v - (dx / 2.0)))

		for starting_err_val in starting_err_vals:
			err = starting_err_val

			ystep = 1 if start.y < end.y else -1
			y = start.y

			result = []
			if isinstance(start.x, float) or isinstance(end.x, float):
				assert(False)

			clear = True
			for x in range(start.x, end.x + 1):
				if not steep:
					next_point = Point(x, y)
				else:
					next_point = Point(y, x)

				result.append(next_point)


				err = err - dy
				if (not reverse and err < 0) or (reverse and err <= 0):
					y += ystep
					err += dx

			if find_clear and not clear:
				continue

			if two_pass:
				for i in range(2):
					self.adjust_beam(result)

			if find_clear:
				valid = True
				for p in result:
					if not self.is_point_in_bounds(p):
						valid = False
					elif not self.tiles[p.x][p.y].can_see:
						valid = False
				if not valid:
					continue

			if reverse:
				result.reverse()

			if no_diag:
				insertions = []
				for i in range(len(result)-1):
					p = result[i]
					q = result[i+1]
					if p.x != q.x and p.y != q.y:
						if prng.random() > .5:
							insertions.append((Point(p.x, q.y), i))
						else:
							insertions.append((Point(q.x, p.y), i))

				insert_num = 0
				for new_point, index in insertions:
					result.insert(insert_num + index, new_point)
					insert_num += 1

			return result

		# If we are looking for a clear path but none are clear return the default
		assert(find_clear)
		return []
		#return self.get_points_in_line(start, end, find_clear=False)

	def set_default_resistances(self, unit):

		if Tags.Demon in unit.tags:
			unit.resists.setdefault(Tags.Holy, -100)
			unit.resists.setdefault(Tags.Dark, 100)

		if Tags.Metallic in unit.tags:
			unit.resists.setdefault(Tags.Fire, 50)
			unit.resists.setdefault(Tags.Physical, 50)
			unit.resists.setdefault(Tags.Ice, 75)
			unit.resists.setdefault(Tags.Lightning, 100)

		if Tags.Undead in unit.tags:
			unit.resists.setdefault(Tags.Holy, -100)
			unit.resists.setdefault(Tags.Dark, 100)
			unit.resists.setdefault(Tags.Ice, 50)

		if Tags.Glass in unit.tags:
			unit.resists.setdefault(Tags.Fire, 50)
			unit.resists.setdefault(Tags.Physical, -100)
			unit.resists.setdefault(Tags.Lightning, 100)
			unit.resists.setdefault(Tags.Ice, 100)

		# Poison only works on living, nature, or demons.  Not so hot vs arcane, constructs, ect.
		if Tags.Living in unit.tags:
			unit.resists.setdefault(Tags.Poison, 0)
		if Tags.Nature in unit.tags:
			unit.resists.setdefault(Tags.Poison, 0)
		elif Tags.Demon in unit.tags:
			unit.resists.setdefault(Tags.Poison, 0)
		else:
			unit.resists.setdefault(Tags.Poison, 100)

		# Creatures with radius should also uh 'resist' stuns
		if unit.radius:
			unit.gets_clarity = True

	def can_add_cloud(self, p):
		t = self.tiles[p.x][p.y]
		if t.cloud:
			return False
		if not (t.can_walk or t.can_fly):
			return False
		return True

	def add_obj(self, obj, x, y):
		obj.x = x
		obj.y = y
		obj.level = self

		if not hasattr(obj, 'level_id'):
			obj.level_id = self.level_id

		if isinstance(obj, Unit):
			self.event_manager.raise_event(EventOnUnitPreAdded(obj), obj)

			if obj.max_hp <= 1:
				obj.max_hp = 1

			if not obj.cur_hp:
				obj.cur_hp = obj.max_hp
				assert(obj.cur_hp > 0)
				
			
			for i in range(-obj.radius, obj.radius+1):
				for j in range(-obj.radius, obj.radius+1):
					cur_x = x + i
					cur_y = y + j

					if not self.tiles[cur_x][cur_y].unit is None:
						print("Cannot add %s at %s, already has %s" % (obj.name, str((x, y)), self.tiles[cur_x][cur_y].unit.name))
						assert(self.tiles[cur_x][cur_y].unit is None)

					self.tiles[cur_x][cur_y].unit = obj

			# Hack- allow improper adding in monsters.py
			for spell in obj.spells:
				spell.caster = obj
				spell.owner = obj

			self.set_default_resistances(obj)

			for buff in list(obj.buffs):
				# Apply unapplied buffs- these can come from Content on new units
				could_apply = buff.apply(obj) != ABORT_BUFF_APPLY

				# Remove buffs which cannot be applied (happens with stun + clarity potentially)
				if not could_apply:
					obj.buffs.remove(obj)

				# Monster buffs are all passives
				if not obj.is_player_controlled:
					buff.buff_type = BUFF_TYPE_PASSIVE

			self.units.append(obj)
			self.event_manager.raise_event(EventOnUnitAdded(obj), obj)

			obj.ever_spawned = True

		elif isinstance(obj, Cloud):

			# kill any existing clouds
			cur_cloud = self.tiles[x][y].cloud 
			if cur_cloud is not None:

				if cur_cloud.can_be_replaced_by(obj):
					cur_cloud.kill()
				else:
					return

			self.tiles[x][y].cloud = obj
			self.clouds.append(obj)

		elif isinstance(obj, Prop):
			self.add_prop(obj, x, y)

		else:
			assert(False) # Unknown obj type

	def remove_obj(self, obj):
		if isinstance(obj, Unit):

			# Unapply to unsubscribe
			for buff in obj.buffs:
				buff.unapply()

			radius = obj.radius if hasattr(obj, 'radius') else 0
			
			for i in range(-radius, radius+1):
				for j in range(-radius, radius+1):
					cur_x = obj.x + i
					cur_y = obj.y + j
					
					assert(self.tiles[cur_x][cur_y].unit == obj)
					self.tiles[cur_x][cur_y].unit = None

			assert(obj in self.units)
			self.units.remove(obj)

		if isinstance(obj, Cloud):
			assert(self.tiles[obj.x][obj.y].cloud == obj)
			self.tiles[obj.x][obj.y].cloud = None
			self.clouds.remove(obj)

		if isinstance(obj, Prop):
			self.remove_prop(obj)

		obj.removed = True

	def add_prop(self, prop, x, y):
		prop.x = x
		prop.y = y
		prop.level = self
		self.tiles[x][y].prop = prop
		self.props.append(prop)

	def remove_prop(self, prop):
		self.props.remove(prop)
		self.tiles[prop.x][prop.y].prop = None 

	def spawn_player(self, player_unit):
		self.player_unit = player_unit
		self.add_obj(player_unit, self.start_pos.x, self.start_pos.y)

		prop = self.tiles[self.start_pos.x][self.start_pos.y].prop
		if prop:
			prop.on_player_enter(player_unit)

	def summon(self, owner, unit, target=None, radius=5, team=None, sort_dist=True):
		if not target:
			target = owner
			
		p = self.get_summon_point(target.x, target.y, radius_limit=radius, flying=unit.flying, sort_dist=sort_dist)
		if not team:
			team = owner.team
		unit.team = team

		if p:
			self.add_obj(unit, p.x, p.y)
			self.show_effect(p.x, p.y, Tags.Conjuration)
			return unit
		else:
			return False

	def deal_damage(self, x, y, amount, damage_type, source, flash=True):

		# Auto make effects if none were already made
		if flash:
			effect = Effect(x, y, damage_type.color, Color(0, 0, 0), 12)
			if amount == 0:
				effect.minor = True
			self.effects.append(effect)

		cloud = self.tiles[x][y].cloud
		if cloud and amount > 0:
			cloud.on_damage(damage_type)

		unit = self.get_unit_at(x, y)
		if not unit:
			return 0
		if not unit.is_alive():
			return 0

		# Raise pre damage event (for conversions)
		orig_amount = amount

		# Factor in shields and resistances after raising the raw pre damage event
		resist = unit.resists.get(damage_type, 0)

		# Cap effective resists at 100- shenanigans ensue if we do not
		resist = min(resist, 100)

		if resist:
			multiplier = (100 - resist) / 100.0
			amount = int(math.ceil(amount * multiplier))

		pre_damage_event = EventOnPreDamaged(unit, orig_amount, amount, damage_type, source)
		self.event_manager.raise_event(pre_damage_event, unit)

		# Logging strings
		unit_log_name = unit.name.replace(' ', '_')

		if self.player_unit:
			unit_log_color = 'wizard' if unit.is_player_controlled else 'ally' if not are_hostile(unit, self.player_unit) else 'enemy'
		else:
			unit_log_color = 'enemy'

		source_str = source.name
		"%s %s" % (source.owner.name, source.name) if source.owner else source.name
		if source.owner:
			if self.player_unit:
				source_color = 'wizard' if source.owner.is_player_controlled else 'ally' if not are_hostile(source.owner, self.player_unit) else 'enemy'
			else:
				source_color = 'enemy'
					
			source_owner_str = "[%s:%s]" % (source.owner.name.replace(' ', '_'), source_color)			
		
		if amount > 0 and unit.shields > 0:
			unit.shields = unit.shields - 1
			self.combat_log.debug("[%s:%s] blocked [%d_%s:%s] damage from %s" % (unit_log_name, unit_log_color, amount, damage_type.name, damage_type.name, source_str))
			self.show_effect(unit.x, unit.y, Tags.Shield_Expire)
			evt = EventOnShieldRemoved(unit)
			self.event_manager.raise_event(evt)		
			return 0

		# Cap damage to current hp, cap healing to missing hp
		if amount > 0:
			amount = min(amount, unit.cur_hp)
		elif amount < 0:
			amount = max(amount, unit.cur_hp - unit.max_hp)

		unit.cur_hp = unit.cur_hp - amount

		unit_str = "[%s:%s]" % (unit_log_name, unit_log_color)
		dmg_str = "[%d_%s:%s]" % (amount, damage_type.name, damage_type.name)

		is_temp_buff = isinstance(source, Buff) and source.buff_type in (BUFF_TYPE_BLESS, BUFF_TYPE_CURSE)

		# Logging
		if amount > 0:
			# Case 1, damage by spells or buffs with owners
			if source.owner and not is_temp_buff:
				self.combat_log.debug("%s deals %s damage to %s with %s" % (source_owner_str, dmg_str, unit_str, source.name))

			# Case 2, damage by spells or buffs without owners (aka: storm clouds, poison, ect)
			else:
				self.combat_log.debug("%s takes %s damage from %s" % (unit_str, dmg_str, source.name))
		
		elif amount < 0:
			if not is_temp_buff:
				self.combat_log.debug("%s heals %s for [%d:heal] with %s" % (source_owner_str, unit_str, -amount, source.name))
			else:
				self.combat_log.debug("%s is healed for [%d:heal] from %s" % (unit_str, -amount, source.name))

		# Processing
		if amount < 0:
			evt = EventOnHealed(unit, amount, source)
			self.event_manager.raise_event(evt, unit)

		elif amount > 0:
			# Record damage sources when a player unit exists (aka not in unittests)
			if self.player_unit:
				# Enemy
				if are_hostile(unit, self.player_unit):
					key = source.name
					if source.owner and source.owner.source and not (isinstance(source, Buff) and source.buff_type == BUFF_TYPE_CURSE):
						key = source.owner.name

					self.damage_dealt_sources[key] += amount
					self.turn_summary.damage_dealt[key] += amount
				# Ally/Self
				else:
					if isinstance(source, Buff) and source.buff_type == BUFF_TYPE_CURSE:
						key = source.name
					elif source.owner:
						key = source.owner.name
					else:
						key = source.name	
					
					# Self
					if unit == self.player_unit:
						self.damage_taken_sources[key] += amount
						self.turn_summary.self_damage_taken[key] += amount
					# Ally
					else:
						self.turn_summary.ally_damage_taken[key] += amount
	

			damage_event = EventOnDamaged(unit, amount, damage_type, source)
			self.event_manager.raise_event(damage_event, unit)
		
			if (unit.cur_hp <= 0):
				unit.kill(damage_event = damage_event)			

				if (unit.cur_hp <= 0):
					unit.kill(damage_event = damage_event)			
				
			if (unit.cur_hp > unit.max_hp):
				unit.cur_hp = unit.max_hp
		# set amount to 0 if there is no unit- ie, if an empty tile or dead unit was hit
		else:
			amount = 0

		if (unit.cur_hp > unit.max_hp):
			unit.cur_hp = unit.max_hp

		return amount

	def flash(self, x, y, color):
		self.effects.append(Effect(x, y, color, Color(0, 0, 0), 12))

	def show_effect(self, x, y, effect_tag, fill_color=Color(0, 0, 0), minor=False, speed=1):
		effect = Effect(x, y, effect_tag.color, fill_color, 12)
		effect.minor = minor
		effect.speed = speed
		self.effects.append(effect)

	def show_path_effect(self, start, finish, effect_tag, fill_color=Color(0, 0, 0), minor=False, straight=False, inclusive=True):

		unit = Unit()
		unit.can_fly = True
		path = self.find_path(start, finish, unit, pythonize=True, cosmetic=True)
		if straight or not path:
			path = self.get_points_in_line(start, finish)

		if not inclusive:
			path = path[0:-1]

		i = 0
		for p in path:
			if isinstance(effect_tag, list):
				i += 1
				cur_tag = effect_tag[i % len(effect_tag)]
			else:
				cur_tag = effect_tag

			self.show_effect(p.x, p.y, cur_tag, fill_color, minor)


	def leap_effect(self, x, y, color, unit):
		effect = Effect(x, y, Tags.Leap.color, color, 12)
		effect.leap_unit = unit
		self.effects.append(effect)

	def projectile_effect(self, x, y, proj_name, proj_origin, proj_dest, proj_color=None):
		if not proj_color:
			proj_color = Color(0, 0, 0)
		effect = Effect(x, y, Tags.Arrow.color, proj_color, 7)
		effect.proj_name = proj_name
		effect.proj_origin = proj_origin
		effect.proj_dest = proj_dest
		self.effects.append(effect)

	def queue_spell(self, spell):
		assert(hasattr(spell, "__next__"))
		self.active_spells.append(spell)

	def are_hostile(self, unit1, unit2):
		return are_hostile(unit1, unit2)

	def get_units_in_ball(self, center, radius, diag=False):
		return [u for u in self.units if distance(Point(u.x, u.y), center, diag=diag) <= radius + u.radius]

	def get_units_in_los(self, point):
		units = set()
		for t in self.get_points_in_los(point):
			u = self.get_unit_at(*t)
			if u:
				units.add(u)
		return units
		
	def get_points_in_los(self, point):
		for i in range(0, len(self.tiles)):
			for j in range(0, len(self.tiles[i])):
				if self.can_see(point.x, point.y, i, j):
					yield Point(i, j)

	def all_enemies_dead(self):
		return len([u for u in self.units if self.are_hostile(self.player_unit, u)]) == 0

	def set_brush_tileset(self, tileset):
		self.brush_tileset = tileset

	def make_wall(self, x, y, calc_glyph=True):

		tile = self.tiles[x][y]
		tile.can_walk = False
		tile.can_see = False
		tile.can_fly = False
		tile.is_chasm = False
		tile.name = "Wall"
		tile.description = "Solid rock"
		
		if self.brush_tileset:
			tile.tileset = self.brush_tileset

		if calc_glyph:
			tile.calc_glyph()

		self.clear_tile_sprite(tile)

		if self.tcod_map:
			libtcod.map_set_properties(self.tcod_map, tile.x, tile.y, tile.can_see, tile.can_walk)

	def make_floor(self, x, y, calc_glyph=True):

		tile = self.tiles[x][y]
		tile.can_walk = True
		tile.can_see = True
		tile.can_fly = True
		tile.is_chasm = False
		tile.name = "Floor"
		tile.description = "A rough rocky floor"

		if self.brush_tileset:
			tile.tileset = self.brush_tileset

		if calc_glyph:
			tile.calc_glyph()

		self.clear_tile_sprite(tile)

		if self.tcod_map:
			libtcod.map_set_properties(self.tcod_map, tile.x, tile.y, tile.can_see, tile.can_walk)

	def make_chasm(self, x, y, calc_glyph=True):
		tile = self.tiles[x][y]
		tile.can_walk = False
		tile.can_see = True
		tile.can_fly = True
		tile.is_chasm = True
		tile.name = "The Abyss"
		tile.description = "Look closely and you might see the glimmer of distant worlds."

		if calc_glyph:
			tile.calc_glyph()

		self.clear_tile_sprite(tile)

		if self.tcod_map:
			libtcod.map_set_properties(self.tcod_map, tile.x, tile.y, tile.can_see, tile.can_walk)

	def clear_tile_sprite(self, tile):
		if not self.turn_no:
			return

		for p in self.get_points_in_rect(tile.x - 1, tile.y - 1, tile.x + 1, tile.y + 1):
			self.tiles[p.x][p.y].sprites = None


	def make_map(self):
		self.tcod_map = libtcod.map_new(len(self.tiles), len(self.tiles[0]))
		for tile in self.iter_tiles():
			libtcod.map_set_properties(self.tcod_map, tile.x, tile.y, tile.can_see, tile.can_walk)

	def can_see(self, x1, y1, x2, y2, light_walls=False):
		if not hasattr(self, 'tcod_map') or not self.tcod_map:
			self.make_map()

		if not light_walls and (not self.tiles[x1][y1].can_see or not self.tiles[x2][y2].can_see):
			return False

		libtcod.map_compute_fov(self.tcod_map, x1, y1, radius=40, light_walls=False, algo=self.fov)
		first = libtcod.map_is_in_fov(self.tcod_map, x2, y2)

		if first:
			return True

		# Force symmetry permissively
		else:
			libtcod.map_compute_fov(self.tcod_map, x2, y2, radius=40, light_walls=False, algo=self.fov)
			return libtcod.map_is_in_fov(self.tcod_map, x1, y1)

	def set_tileset(self, tileset):
		for tile in self.iter_tiles():
			tile.tileset = tileset

	def get_random_sublevel(self, randomizer):
		xsize = randomizer.randint(10, 20)
		ysize = randomizer.randint(10, 20)
		xstart = randomizer.randint(0, self.size - xsize - 1)
		ystart = randomizer.randint(0, self.size - ysize - 1)
		return SubLevel(self, xstart, ystart, xsize, ysize, randomizer)

	def get_random_lump(self, size, randomizer):
		start = Point(randomizer.randint(0, self.size - 1), randomizer.randint(0, self.size - 1))
		candidates = [start]
		chosen = set()
		for j in range(size):
			cur_point = randomizer.choice(candidates)
			candidates.remove(cur_point)

			chosen.add(cur_point)

			for point in self.get_points_in_ball(cur_point.x, cur_point.y, 1):
				if point not in candidates and point not in chosen:
					candidates.append(point)

		return list(chosen)

# A class used by Vaults in order to treat a subsection of the level as a whole level for mutators
class SubLevel():

	def __init__(self, level, xstart, ystart, xsize, ysize, randomizer):
		self.master_level = level
		self.level = self # hack for levelgen helpers
		self.xstart = xstart
		self.ystart = ystart
		self.width = xsize
		self.height = ysize

		self.random = randomizer

	def get_spawn_points(self):
		# Find points to put stuff
		floor_spawn_points = []
		wall_spawn_points = []
		for i in range(self.width):
			for j in range(self.height):
				
				cur_point = self.translate_coords(i, j)
				if not cur_point:
					continue

				if self.master_level.get_unit_at(cur_point[0], cur_point[1]):
					continue

				if self.master_level.can_walk(cur_point[0], cur_point[1]):
					floor_spawn_points.append(cur_point)

				else:
					if len([p for p in self.master_level.get_adjacent_points(cur_point)]) > 1:
						wall_spawn_points.append(cur_point)

		self.random.shuffle(floor_spawn_points)
		self.random.shuffle(wall_spawn_points)

		return floor_spawn_points, wall_spawn_points

	def translate_coords(self, x, y):
		if x >= self.width:
			return None
		if y >= self.height:
			return None

		new_coords = Point(x + self.xstart, y + self.ystart)
		return new_coords

	def iter_tiles(self):
		for i in range(0, self.width):
			for j in range(0, self.height):
				coords = self.translate_coords(i, j)
				if coords is not None:
					yield self.master_level.tiles[coords[0]][coords[1]]

	def set_tileset(self, tileset):
		for tile in self.iter_tiles():
			tile.tileset = tileset

	def fill_walls(self):
		for i in range(0, self.width):
			for j in range(0, self.height):
				self.make_wall(i, j)

	def fill_chasms(self):
		for i in range(0, self.width):
			for j in range(0, self.height):
				self.make_chasm(i + self.xstart, j + self.ystart)

	def fill_floors(self):
		for i in range(0, self.width):
			for j in range(0, self.height):
				self.make_floor(i + self.xstart, j + self.ystart)

	def make_floor(self, x, y):
		translated_coords = self.translate_coords(x, y)
		if translated_coords is None:
			return

		self.master_level.make_floor(translated_coords[0], translated_coords[1])

	def make_chasm(self, x, y):
		translated_coords = self.translate_coords(x, y)
		if translated_coords is None:
			return

		self.master_level.make_chasm(translated_coords[0], translated_coords[1])

	def make_wall(self, x, y):
		translated_coords = self.translate_coords(x, y)
		if translated_coords is None:
			return

		self.master_level.make_wall(translated_coords[0], translated_coords[1])

	def add_obj(self, obj, x, y):
		translated_coords = self.translate_coords(x, y)
		if translated_coords is None:
			return

		self.master_level.add_obj(obj, translated_coords[0], translated_coords[1])


class TurnSummary():

	def __init__(self):
		self.ally_kill_counts = defaultdict(lambda: 0)
		self.enemy_kill_counts = defaultdict(lambda: 0)
		self.ally_damage_taken = defaultdict(lambda: 0)
		self.damage_dealt = defaultdict(lambda: 0)
		self.self_damage_taken = defaultdict(lambda: 0)

	def clear(self):
		self.ally_kill_counts.clear()
		self.enemy_kill_counts.clear()
		self.ally_damage_taken.clear()
		self.damage_dealt.clear()
		self.self_damage_taken.clear()

class NameLookupCollection():
	def __init__(self, elements):
		self.elements = elements

	def __getattr__(self, attr_name):
		if attr_name == 'elements':
			raise AttributeError()
		if 'elements' not in self.__dict__:
			raise AttributeError()
		candidates = [t for t in self.elements if t.name == attr_name]
		assert(len(candidates) == 1)
		return candidates[0]

	def __iter__(self):
		return self.elements.__iter__()

Tag = namedtuple("Tag", "name color asset", defaults=(None,))

class Tag():
	def __init__(self, name, color, asset=None):
		self.name = name
		self.color = color
		self.asset = asset

	def __hash__(self):
		return hash((self.name, self.color))

	def __eq__(self, other):
		if not isinstance(other, Tag):
			return False
		return self.color == other.color

Tags = NameLookupCollection([
	Tag("Physical", Color(230, 210, 210)),
	Tag("Fire", Color(229, 28, 35)),
	Tag("Lightning", Color(255, 238, 88)),
	Tag("Ice", Color(79, 195, 247)),
	Tag("Nature", Color(114, 213, 114)),
	Tag("Arcane", Color(240, 98, 146)),
	Tag("Dark", Color(156, 39, 176)),
	Tag("Holy", Color(246, 254, 141)),
	Tag("Sorcery", Color(233, 30, 99)),
	Tag("Conjuration", Color(243, 108, 96)),
	Tag("Enchantment",  Color(49, 164, 144)),
	Tag("Word", Color(255, 213, 79)),
	Tag("Orb", Color(248, 168, 183)),
	Tag("Dragon", Color(176, 18, 10)),
	Tag("Translocation", Color(186, 104, 200)),
	Tag("Undead", Color(97, 97, 97)),
	Tag("Elemental", Color(255, 235, 59)),
	Tag("Heal", Color(66, 189, 66)),
	Tag("Acid", Color(66, 189, 65)),
	Tag("Demon", Color(240, 70, 70)),
	Tag("Spider", Color(10, 126, 7)),
	Tag("Poison", Color(66, 189, 65)),
	Tag("Living", Color(174, 213, 129)),
	Tag("Construct", Color(188, 170, 164)),
	Tag("Metallic", Color(144, 156, 186)),
	Tag("Eye", Color(255, 255, 255)),
	Tag("Glass", Color(43, 175, 43)),
	Tag("Chaos", Color(255, 171, 77)),
	Tag("Blood", Color(134, 13, 7)),
	Tag("Tongue", Color(236, 94, 149)),
	Tag("Slime", Color(206, 220, 56)),
	# Getting hacky here
	Tag("Shield", Color(77, 253, 252)),

	# Super hacky now
	Tag("Buff_Apply", Color(0, 0, 1)),
	Tag("Debuff_Apply", Color(0, 0, 2)),
	Tag("Shield_Apply", Color(0, 0, 3)),
	Tag("Shield_Expire", Color(0, 0, 4)),
	Tag("Sound_Effect", Color(0, 0, 5)),
	Tag("Leap", Color(0, 0, 6)),

	Tag("Arrow", Color(0, 0, 7)),	
	Tag("Petrification", Color(0, 0, 8)),
	Tag("Glassification", Color(0, 0, 9)),

	Tag("Immolate", Color(0, 0, 10)),
	Tag("Thunderstrike", Color(0, 0, 11)),
	Tag("ArmageddonBlade", Color(0, 0, 12)),
])

damage_tags = [
	Tags.Physical,
	Tags.Fire,
	Tags.Lightning,
	Tags.Dark,
	Tags.Poison,
	Tags.Holy,
	Tags.Arcane,
	Tags.Ice
]

Knowledges = [
	Tags.Fire,
	Tags.Ice,
	Tags.Lightning,
	Tags.Nature,
	Tags.Dark,
	Tags.Holy,
	Tags.Arcane,
	Tags.Sorcery,
	Tags.Conjuration,
	Tags.Enchantment
]

attr_colors = {
	'damage': COLOR_DAMAGE,
	'range': COLOR_RANGE,
	'minion_health': Tags.Conjuration.color,
	'minion_damage': Tags.Conjuration.color,
	'breath_damage': Tags.Conjuration.color,
	'minion_duration': Tags.Conjuration.color,
	'minion_range': COLOR_RANGE,
	'duration': Tags.Enchantment.color,
	'max_charges': COLOR_CHARGES,
	'radius': Tags.Sorcery.color,
	'num_summons': COLOR_CHARGES,
	'num_targets': COLOR_CHARGES,
	'shields': COLOR_SHIELD,
	'shot_cooldown': Tags.Enchantment.color, # TODO- different color?
	'strikechance': Tags.Sorcery.color,
	'cooldown': Tags.Enchantment.color,
	'cascade_range': COLOR_CHARGES,
	'heal' : Tags.Heal.color
}

