from Level import * # NOSONAR
from Monsters import * # NOSONAR
from Spells import * # NOSONAR
from Consumables import * # NOSONAR
from Equipment import * # NOSONAR
from Shrines import * # NOSONAR
from RareMonsters import * # NOSONAR
from Variants import roll_variant
import random
from collections import namedtuple
from BossSpawns import * # NOSONAR
from LevelGenHelpers import * # NOSONAR
from Vaults import roll_vault, vault_table
from FinalBosses import * # NOSONAR

LEVEL_SIZE = 33

def set_level_size(new_size):
	global LEVEL_SIZE
	LEVEL_SIZE = new_size

USE_VARIANTS = True

import sys

import logging
level_logger = logging.getLogger("Level")
level_logger.setLevel(logging.DEBUG)
level_logger.propagate = False
level_logger.addHandler(logging.FileHandler('level_log.txt', mode='w'))

class Biome():

	def __init__(self, tileset, tags=None, waters=None, stars=None, limit_walls=False, needs_chasms=False, min_level=0):
		self.tileset = tileset
		self.tags = tags
		self.waters = waters if waters is not None else default_water_table
		self.stars = stars
		self.limit_walls = limit_walls
		self.needs_chasms = needs_chasms
		self.min_level = min_level

	def can_spawn(self, levelgen):
		if levelgen.difficulty < self.min_level:
			return False

		# If the biome has tag reqs, insist that the primary spawn has those tags
		if self.tags:
			if not any(t for t in self.tags if t in levelgen.primary_spawn().tags):
				return False

		return True

WATER_BLUE = "water4/blue1"
WATER_TEAL = "water4/blue2"
WATER_BROWN = "water4/brown1"
WATER_GREEN = "water4/green1"
WATER_RED = "water4/red1"

default_water_table = [
	WATER_BLUE,
	WATER_BLUE,
	WATER_BLUE,
	WATER_RED,
	WATER_RED,
	WATER_BROWN,
	WATER_TEAL,
	WATER_GREEN,
	None,
	None
]

all_biomes = [
	Biome('stone'),
	Biome('cavern'),
	Biome('dead woods', tags=[Tags.Nature, Tags.Undead]),
	#Biome('dark woods', tags=[Tags.Living]),
	Biome('dying woods', tags=[Tags.Undead, Tags.Dark], limit_walls=True, needs_chasms=True),
	Biome('flesh', tags=[Tags.Demon], needs_chasms=True),
	Biome('fossil', tags=[Tags.Nature, Tags.Dragon]),
	Biome('giant skull', tags=[Tags.Undead, Tags.Dragon]),
	Biome('glass', tags=[Tags.Arcane], needs_chasms=True, limit_walls=True),
	#Biome('ruby', tags=[Tags.Fire]),
	#Biome('winter', tags=[Tags.Ice]),
	#Biome('winter woods', tags=[Tags.Nature, Tags.Ice]),
	#Biome('spooky', tags=[Tags.Dark, Tags.Undead]),
	#Biome('sea cave', tags=[Tags.Dragon, Tags.Arcane]),
	#Biome('night stone', tags=[Tags.Dark, Tags.Undead]),
	Biome('brown mushroom', tags=[Tags.Living, Tags.Arcane], limit_walls=True),
	Biome('dungeon', tags=[Tags.Construct, Tags.Dark]),
	Biome('orc fortress', tags=[Tags.Construct, Tags.Dark]),
	#Biome('winter mushroom', tags=[Tags.Ice]),
	Biome('purple bubble', tags=[Tags.Arcane, Tags.Demon], needs_chasms=True, limit_walls=True),
	Biome('green mushroom', tags=[Tags.Living, Tags.Nature], limit_walls=True),
	#Biome('giant ice skull', tags=[Tags.Ice, Tags.Undead, Tags.Dark]),
	Biome('giant dirt skull', tags=[Tags.Undead, Tags.Nature, Tags.Dark]),
	#Biome('giant blood skull', tags=[Tags.Demon, Tags.Undead]),
	Biome('dark mushroom', tags=[Tags.Dark], limit_walls=True),
	#Biome('brown desert', tags=[Tags.Dark]),
	Biome('green bubble', tags=[Tags.Arcane, Tags.Nature], needs_chasms=True),
	#Biome('red bubble', tags=[Tags.Arcane, Tags.Demon]),
	#Biome('bug forest', tags=[Tags.Ice]),
	#Biome('arcane dream', tags=[Tags.Arcane]),
	#Biome('blood crater', tags=[Tags.Demon, Tags.Fire]),
	#Biome('dark dream', tags=[Tags.Dark]),
	Biome('mossy hills', tags=[Tags.Nature], needs_chasms=True, limit_walls=True),
	Biome('green mystery', tags=[Tags.Nature, Tags.Arcane, Tags.Construct]),
	Biome('blue mystery', tags=[Tags.Arcane, Tags.Holy, Tags.Construct]),
	Biome('brown crater', tags=[Tags.Living], limit_walls=True),
	Biome('castle gray'),
	Biome('city gray'),
	#Biome('dragon fire', tags=[Tags.Fire]),
	#Biome('dragon ice', tags=[Tags.Ice]),
	Biome('flesh purple', tags=[Tags.Undead]),
	Biome('lab purple', tags=[Tags.Arcane, Tags.Dark]),
	Biome('library brown')
]

def random_point(levelgen):
	return Point(levelgen.random.randint(0, LEVEL_SIZE - 1), levelgen.random.randint(0, LEVEL_SIZE - 1))

def make_scroll_shop():
	shop = Shop()
	shop.sprite.char = chr(20)
	shop.sprite.color = COLOR_MANA
	shop.items = [scroll(spell()) for spell in all_player_spells]
	self.random.shuffle(shop.items)
	shop.items = shop.items[:7]
	shop.currency = CURRENCY_PICK
	shop.name = "Arcane Library"
	shop.description = "Contains knowlege of:\n\n"
	for spell in shop.items:
		shop.description += spell.name + "\n"
	shop.description += "\n...but you will only have time to learn one"
	
	return shop

def horde_level(levelgen):
	levelgen.bosses = []
	levelgen.num_generators *= 3
	levelgen.num_monsters *= 5
	levelgen.num_monsters += 8

def wizard_level(levelgen):
	levelgen.num_monsters = 0
	levelgen.num_generators = 0
	levelgen.primary_spawn = None
	levelgen.secondary_spawn = None
	levelgen.bosses.clear()
	
	wizards = [levelgen.random.choice(all_wizards)[0] for _ in range(3)]

	numwizards = (levelgen.difficulty // 2) + levelgen.random.randint(0, 3)

	for _ in range(numwizards):
		wizard = levelgen.random.choice(wizards)()
		levelgen.bosses.append(wizard)

def beast_level(levelgen):
	levelgen.num_monsters = 0
	levelgen.num_generators = 0
	levelgen.primary_spawn = None
	levelgen.secondary_spawn = None
	levelgen.bosses.clear()
	
	numwizards = (levelgen.difficulty // 5) + levelgen.random.randint(0, 1)
	for _ in range(numwizards):
		beast = levelgen.random.choice(big_monsters)()
		levelgen.bosses.append(beast)

def mutant_level(levelgen):

	spawn_level = get_spawn_min_max(levelgen.difficulty)[0] - 1
	spawn_level = max(spawn_level, 1)
	
	levelgen.primary_spawn = levelgen.random.choice([m for m, l, in spawn_options if l == spawn_level])
	levelgen.secondary_spawn = levelgen.random.choice([m for m, l, in spawn_options if l == spawn_level])

	modifier = BossSpawns.roll_modifiers(levelgen.difficulty, levelgen.primary_spawn, prng=levelgen.random)[0]

	spawn_func_p = levelgen.primary_spawn
	spawn_func_s = levelgen.secondary_spawn

	levelgen.primary_spawn = lambda : BossSpawns.apply_modifier(modifier, spawn_func_p(), apply_hp_bonus=True)
	levelgen.secondary_spawn = lambda : BossSpawns.apply_modifier(modifier, spawn_func_s(), apply_hp_bonus=True)

	levelgen.bosses = []
	levelgen.add_elites()

	for b in levelgen.bosses:
		BossSpawns.apply_modifier(modifier, b, apply_hp_bonus=True)
	

level_mutators = [
	horde_level,
	wizard_level,
	beast_level,
	mutant_level
]

class LevelGenerator():

	def _init_rng(self, seed):
		self.next_level_seeds = None			
		self.random = random.Random()
		if seed:
			level_logger.debug("Seeding levelgen with %f" % seed)
			self.random = random.Random(seed)
			if self.game:
				self.next_level_seeds = self.game.get_seeds(self.difficulty)
				self.random.shuffle(self.next_level_seeds)
		self.level_id = self.random.randint(0, 1000000)

	def _init_scaling_params(self):
		self.num_xp = 2
		if self.difficulty >= 5:
			self.num_xp = 3
		if self.difficulty >= 10:
			self.num_xp = 4
		if self.difficulty >= 15:
			self.num_xp = 5

		self.num_start_points = self.random.choice([5, 8, 10, 15, 20, 30, 40, 50, 60, 75])
		self.reconnect_chance = self.random.choice([0, 0, .2, .2, .5, .5])
		self.num_open_spaces = self.random.choice([0, 0, 0, 2, 3, 5, 7, 12])
		self.num_exits = 3

		self.primary_spawn, self.secondary_spawn = self.get_spawns()

		if self.difficulty <= 3:
			self.biome = all_biomes[0]
		else:
			self.biome = self.random.choice([b for b in all_biomes if b.can_spawn(self)])

	def _init_spawns(self):
		if self.difficulty < 5:
			self.num_monsters = self.random.randint(6, 12)
			max_generators = 3
			min_generators = 3
		else:
			self.num_monsters = self.random.randint(12, 20)
			if self.difficulty < 10:
				max_generators = 5
				min_generators = 3
			elif self.difficulty < 20:
				max_generators = 7
				min_generators = 4
			else:
				max_generators = 9
				min_generators = 5
		
		self.num_generators = 2 if self.difficulty == 2 else self.random.randint(min_generators, max_generators)
		self._init_challenge_mods()

	def _init_challenge_mods(self):
		if self.difficulty >= 2:
			self.add_elites()

		if self.difficulty <= 4:
			num_challenge_mods = 0
		elif self.difficulty < 8:
			num_challenge_mods = 1
		else:
			num_challenge_mods = 2
			
		for _ in range(num_challenge_mods):
			self.add_challenge_mod()

		if 6 < self.difficulty < 21 and self.random.random() < .2:
			modifier = self.random.choice(level_mutators)
			modifier(self)

		if self.difficulty >= 14:
			self.add_super_challenge()

		if self.difficulty >= 19:
			self.add_super_challenge()

	def _init_special_levels(self):
		if self.difficulty == 1:
			self.num_generators = 1
			if 'forcespawn' not in sys.argv:
				self.num_monsters = 4
			else:
				self.num_monsters = 1
			self.num_libraries = 2
			self.num_elites = 0
			self.num_open_spaces = 5
			self.num_shrines = 0
			self.num_scrolls = 0

			if 'forcerare' in sys.argv:
				self.num_monsters = 0
				self.num_generators = 0

		if self.difficulty == LAST_LEVEL - 2:
			self.num_exits = 2

		if self.difficulty == LAST_LEVEL - 1:
			self.bosses.append(roll_final_boss(self.random))
			self.num_exits = 1 # We will generate one later

		if self.difficulty == LAST_LEVEL:
			self.bosses = [Mordred()]
			self.num_libraries = 0
			self.num_shrines = 0
			self.num_generators = 0
			self.num_exits = 0

	def _init_items(self):
		self.shrine = None
		if self.game:
			self.shrine = None if self.difficulty in [1, LAST_LEVEL] else roll_shrine(self.difficulty, self.random, self.game.p1)

		num_consumables = self.random.choice([0, 0, 0, 1, 1, 1, 2, 2, 2])
		if self.difficulty == 1:
			num_consumables = 0

		self.items = []
		for _ in range(num_consumables):
			self.items.append(roll_consumable(prng=self.random))

		if self.difficulty == 2:
			self.items.append(mana_potion())

		self.random.shuffle(self.items)

	def _apply_mutators(self):
		if self.game:
			for m in self.game.mutators:
				m.on_levelgen_pre(self)

	def __init__(self, difficulty, game=None, seed=None, corrupted=False):
		self.difficulty = difficulty
		self.level = None
		self.game = game
		self.corrupted = corrupted
		self.corrupted_tiles = []
		self.bosses = []

		self._init_rng(seed)
		self._init_scaling_params()
		self._init_spawns()
		self._init_special_levels()
		self._init_items()
		self._apply_mutators()

		self.description = self.get_description()


	def get_elites(self):
		_, level = get_spawn_min_max(self.difficulty)

		if self.difficulty < 5:
			modifier = 1
		else:
			modifier = self.random.choice([1, 1, 1, 1, 2, 2])

		level = min(level + modifier, 9)

		if modifier == 1:
			num_elites = self.random.choice([7, 8, 9])
		if modifier == 2:
			num_elites = self.random.choice([4, 5, 6])
		if modifier == 3:
			num_elites = self.random.choice([2, 3])

		if self.difficulty == 1:
			num_elites = self.random.choice([3, 4])

		options = [(s, l) for s, l in spawn_options if l == level]
		spawner = self.random.choice(options)[0]

		units = [spawner() for _ in range(num_elites)] 
		return units

	def add_variant(self):
		spawner = self.get_spawns()[1]

		if 'forcespawn' in sys.argv:
			forcedspawn_name = sys.argv[sys.argv.index('forcespawn') + 1]
			forced_spawn_options = [(spawn, cost) for (spawn, cost) in spawn_options if forcedspawn_name.lower() in spawn.__name__.lower()]
			assert(len(forced_spawn_options) > 0)
			spawner = self.random.choice(forced_spawn_options)[0]
		
		self.bosses.extend(roll_bosses(self.difficulty, spawner, prng=self.random))

	def add_boss(self):
		spawns = roll_rare_spawn(self.difficulty, prng=self.random)
		self.bosses.extend(spawns)

	def add_elites(self):
		elites = self.get_elites()
		self.bosses.extend(elites)

	def add_challenge_mod(self):
		challenges = [self.add_boss, self.add_variant]
		self.random.choice(challenges)()

	def add_boss_wizard(self):
		wizard = self.random.choice(all_wizards)[0]()
		boss_mod = self.random.choice(modifiers)[0]
		apply_modifier(boss_mod, wizard, apply_hp_bonus=True)
		self.bosses.append(wizard)

	def add_boss_spawner(self):
		monster, _ = self.get_spawns(-1)
		
		boss_mod = self.random.choice(modifiers)[0]
		spawn_fn = lambda: BossSpawns.apply_modifier(boss_mod, monster(), apply_hp_bonus=True)
		
		spawner = monster_spawner(spawn_fn)
		spawner.max_hp = 200

		self.bosses.append(spawner)

	def add_giant_monster(self):
		monster = self.random.choice(big_monsters)()
		self.bosses.append(monster)

	def add_super_challenge(self):
		challenges = [self.add_boss_wizard, self.add_boss_spawner, self.add_giant_monster]
		self.random.choice(challenges)()

	def get_spawns(self, level_mod=0):
		min_level, max_level = get_spawn_min_max(self.difficulty + level_mod)

		primary = self.random.choice([m for m, l, in spawn_options if l == max_level])

		if 'forcespawn' in sys.argv:
			forcedspawn_name = sys.argv[sys.argv.index('forcespawn') + 1]
			forced_spawn_options = [(spawn, cost) for (spawn, cost) in spawn_options if forcedspawn_name.lower() in spawn.__name__.lower()]
			assert(len(forced_spawn_options) > 0)
			primary = self.random.choice(forced_spawn_options)[0]

		if self.difficulty > 2:
			secondary = self.random.choice([m for m, l in spawn_options if l == min_level])
		else:
			secondary = None

		return primary, secondary

	def get_spawn_options(self, difficulty, num_spawns=None, tags=None):
		if tags:
			tags = set(tags)



		min_level, max_level = get_spawn_min_max(difficulty)
		if not num_spawns:
			num_spawns = self.random.choice([1, 2, 2, 2, 3, 3, 3])

		choices = spawn_options
		if tags:
			choices = [(s, l) for s, l in spawn_options if tags.intersection(s().tags)]

		spawns = []
		# force 1 higher level spawn
		max_level_options = [(s, l) for s, l in choices if (l == max_level) or (l == max_level - 1)]
		spawns.append(self.random.choice(max_level_options))

		# generate the rest randomly
		other_spawn_options = [(s, l) for s, l, in choices if l >= min_level and l <= max_level and (s, l) not in spawns]
		for _ in range(num_spawns - 2):
			if not other_spawn_options:
				break
			cur_option = self.random.choice(other_spawn_options)
			spawns.append(cur_option)
			other_spawn_options.remove(cur_option)

		return spawns

	def has_spawn(self, spawn_class):
		return any((s, _) for (s, _) in self.spawn_options if s == spawn_class)

	def get_description(self):
		description = "A portal to another realm"
		description += "num_start_points: %d" % self.num_start_points
		description += "reconnect_chance: %.2f" % self.reconnect_chance
		description += "num_open_spaces: %d" % self.num_open_spaces
		return description

	def make_child_generator(self, difficulty=None):
		if not difficulty:
			difficulty = self.difficulty + 1
		
		if self.next_level_seeds:
			seed = self.next_level_seeds.pop()
		else:
			seed = self.random.random()

		return LevelGenerator(difficulty, self.game, seed)

	def make_level(self, check_terrain=True):

		level_logger.debug("\nGenerating level for %d" % self.difficulty)
		level_logger.debug("Level id: %d" % self.level_id)
		level_logger.debug("num start points: %d" % self.num_start_points)
		level_logger.debug("reconnect chance: %.2f" % self.reconnect_chance)
		level_logger.debug("num open spaces: %d" % self.num_open_spaces)


		self.level = Level(LEVEL_SIZE, LEVEL_SIZE)


		self.level.set_tileset(self.biome.tileset)

		can_accept_terrain = False
		attempt = 0
		if check_terrain:
			while (not can_accept_terrain and attempt < 15):
				self.make_terrain()
				can_accept_terrain = self.check_terrain()
				attempt += 1
				if attempt >= 15:
					self.log_level()
					raise RuntimeError("Failed 15 times to generate an acceptable level")
		else:
			self.make_terrain()

		level_logger.debug("Level generated in %d tries" % attempt)

		level_logger.debug("Final layout:")
		self.log_level()

		self.populate_level()

		self.level.gen_params = self
		self.level.calc_glyphs()

		# Always start with blue water so people understand what a chasm is
		if self.difficulty == 1:
			self.level.water = WATER_BLUE

		# Game looks better without water
		self.level.water = None

		if self.game:
			for m in self.game.mutators:
				m.on_levelgen(self)
				


		return self.level

	def log_level(self):
		level_logger.debug('---')
		#Print ascii art of level
		for i in range(LEVEL_SIZE):
			row = ''
			for j in range(LEVEL_SIZE):
				t = self.level.tiles[i][j]
				c = '#'
				if t.can_walk:
					c='.'
				elif t.can_see:
					c = ' '
				row = row + c
			level_logger.debug(row)

		level_logger.debug('---')

	def get_standable_tiles(self, radius=1, flying=False):
		# Return the list of tiles that a n x n monster could stand on
		test_unit = Unit()
		test_unit.radius = radius
		test_unit.can_fly = flying

		results = []

		for t in self.level.iter_tiles():
			if self.level.can_stand(t.x, t.y, test_unit):
				results.append(t)

		return results

	def _get_tiles_to_enlarge(self, radius, flying, standable):
		to_enlarge = []
		for i in range(radius, LEVEL_SIZE - radius):
			for j in range(radius, LEVEL_SIZE - radius):

				# Dont enlarge tiles that can already be stood on, no point in doing this
				if Point(i, j) in standable:
					continue

				t = self.level.tiles[i][j]
				if (flying and t.can_see) or (not flying and t.can_walk):
					to_enlarge.append(t)
		return to_enlarge

	def _enlarge_tile(self, t, radius, flying):
		for i in range(-radius, radius+1):
			for j in range(-radius, radius+1):
				cur_point = Point(t.x + i, t.y + j)
				
				if not flying:
					self.level.make_floor(cur_point.x, cur_point.y)
					continue

				cur_tile = self.level.tiles[cur_point.x][cur_point.y]
				
				# Dont mess with existing floors for the sake of big fliers
				if cur_tile.can_walk:
					continue
				# Otherwise, expand floors into floors, expand chasms into chasms
				elif t.can_walk:
					self.level.make_floor(cur_point.x, cur_point.y)	
				else:
					self.level.make_chasm(cur_point.x, cur_point.y)

	def expand_to_radius(self, radius, flying=False):
		# Put a pathable tile next to each pathable tile so monsters of
		#  the given radius can traverse the level
		
		standable = {Point(t.x, t.y) for t in self.get_standable_tiles(radius=radius, flying=flying)}
		to_enlarge = self._get_tiles_to_enlarge(radius, flying, standable)

		for t in to_enlarge:
			self._enlarge_tile(t, radius, flying)

	def _qualifies_for_connectivity(self, tile, chasm):
		if chasm:
			return tile.can_see
		else:
			return tile.can_walk

	def _make_connectivity_path(self, x, y, chasm):
		if chasm:
			if not self.level.tiles[x][y].can_see:
				self.level.make_chasm(x, y)
		else:
			self.level.make_floor(x, y)

	def _iter_connectivity_neighbors(self, tile, chasm):
		visited = {tile}
		to_visit = [tile]
		while to_visit:
			cur = to_visit.pop()

			for p in self.level.get_points_in_ball(cur.x, cur.y, 1, diag=False):
				t = self.level.tiles[p.x][p.y]
				
				if t in visited:
					continue

				if not self._qualifies_for_connectivity(t, chasm):
					continue

				visited.add(t)
				to_visit.append(t)
				yield t

	def _label_connected_components(self, chasm):
		cur_label = 0
		tile_labels = {}

		for tile in self.level.iter_tiles():
			if not self._qualifies_for_connectivity(tile, chasm):
				continue

			if tile not in tile_labels:
				cur_label += 1
				tile_labels[tile] = cur_label

				for neighbor in self._iter_connectivity_neighbors(tile, chasm):
					tile_labels[neighbor] = cur_label
				
		labels_left = list(set(tile_labels.values()))
		labels_left.sort()
		self.random.shuffle(labels_left)

		return tile_labels, labels_left

	def _find_closest_tiles_between_islands(self, tile_labels, cur_label, labels_left):
		best_dist = 100000
		best_inner = None
		best_outer = None

		def tile_key(t):
			return t.x + 1000*t.y

		for cur_inner in sorted(tile_labels.keys(), key=tile_key):
			if tile_labels[cur_inner] != cur_label:
				continue

			for cur_outer in sorted(tile_labels.keys(), key=tile_key):
				if tile_labels[cur_outer] not in labels_left:
					continue

				cur_dist = distance(cur_inner, cur_outer) + self.random.random()
				if cur_dist < best_dist:
					best_dist = cur_dist
					best_inner = cur_inner
					best_outer = cur_outer

		return best_inner, best_outer

	def _connect_closest_islands(self, tile_labels, labels_left, chasm):
		while len(labels_left) > 1:
			cur_label = labels_left.pop()
			best_inner, best_outer = self._find_closest_tiles_between_islands(tile_labels, cur_label, labels_left)

			if best_inner and best_outer:
				for p in self.level.get_points_in_line(best_inner, best_outer, no_diag=True, prng=self.random):
					self._make_connectivity_path(p.x, p.y, chasm)

	def ensure_connectivity(self, chasm=False):
		tile_labels, labels_left = self._label_connected_components(chasm)
		self._connect_closest_islands(tile_labels, labels_left, chasm)

	def _generate_corrupted_tiles(self, subgen):
		cor_type = self.random.choice([2, 5])
		tiles = []
		
		# White Noise
		if cor_type == 1:
			chance = .5
			for i in range(LEVEL_SIZE):
				for j in range(LEVEL_SIZE):
					if self.random.random() > chance:
						tiles.append((i, j))
		# Border
		elif cor_type == 2:
			border_width = self.random.randint(2, 6)
			tiles = [(t.x, t.y) for t in self.level.iter_tiles() if not is_in_rect(t.x, t.y, border_width, subgen.level)]
		# Circle
		elif cor_type == 3:
			border_width = self.random.randint(0, 5)
			tiles = [(t.x, t.y) for t in self.level.iter_tiles() if not is_in_circle(t.x, t.y, border_width, subgen.level)]
		# Diamond
		elif cor_type == 4:
			border_width = self.random.randint(2, 6)
			tiles = [(t.x, t.y) for t in self.level.iter_tiles() if not is_in_diamond(t.x, t.y, border_width, subgen.level)]		
		# Lump
		elif cor_type == 5:
			lump_size = self.random.randint(50, 500)
			tiles.extend(self.level.get_random_lump(lump_size, self.random))

		return tiles

	def _apply_corruption(self, subgen):
		for x, y in self.corrupted_tiles:
			t = subgen.level.tiles[x][y]

			# Copy tile type
			if t.is_wall():
				self.level.make_wall(x, y)
			elif t.is_floor():
				self.level.make_floor(x, y)
			elif t.is_chasm:
				self.level.make_chasm(x, y)
			# Copy tile tileset
			self.level.tiles[x][y].tileset = t.tileset

			# Copy unit
			if t.unit and not t.unit.radius:
				unit = t.unit
				subgen.level.remove_obj(unit)
				self.level.add_obj(unit, t.x, t.y)

	def corrupt(self):
		subgen = LevelGenerator(difficulty=self.difficulty, corrupted=False)
		
		# No shrine on new level ofc
		subgen.shrine = None

		subgen.make_level()

		self.corrupted_tiles = self._generate_corrupted_tiles(subgen)
		self._apply_corruption(subgen)

	# Check that terrain has enough walls and floors
	def check_terrain(self):
		min_floors = 50
		min_walls = 120
		num_floors = len([t for t in self.level.iter_tiles() if t.can_walk])
		num_walls = len([t for t in self.level.iter_tiles() if not t.can_walk])
		return (num_floors > min_floors) and (num_walls > min_walls)


	def _get_brush_shift_chance(self):
		if self.difficulty > 20: return .35
		if self.difficulty > 15: return .15
		if self.difficulty > 10: return .1
		if self.difficulty > 5: return .05
		return 0

	def _fill_base_terrain(self):
		chasm = self.random.choice([True, False])
		level_logger.debug("Filling with %s" % 'chams' if chasm else 'walls')
		for x in range(LEVEL_SIZE):
			for y in range(LEVEL_SIZE):
				if not chasm:
					self.level.make_wall(x, y)
				else:
					self.level.make_chasm(x, y)

	def _apply_terrain_mutators(self, brush_shift_chance):
		if self.difficulty > 1:
			num_seeds = self.random.randint(1, 3)
			level_logger.debug("Seed mutators:")
			for _ in range(num_seeds):
				mutator = self.random.choice(seed_mutators)
				mutator(self)

				if self.random.random() < brush_shift_chance:
					new_tileset = self.random.choice(all_biomes).tileset
					self.level.set_brush_tileset(new_tileset)

			# Mutate
			level_logger.debug("Extra mutators:")
			num_mutators = self.random.choice([0, 0, 1, 3, 4, ])

			for _ in range(num_mutators):
				mutator = self.random.choice(mutator_table)
				mutator(self)

				if self.random.random() < brush_shift_chance:
					new_tileset = self.random.choice(all_biomes).tileset
					self.level.set_brush_tileset(new_tileset)

		else:
			paths(self)
			lumps(self, num_lumps=5, space_size=140)

	def _fix_boring_level(self, brush_shift_chance):
		self.tidy_border()

		# Ensure atleast 20 walls and 20 floors
		fix_attempts = 10
		min_floors = 50
		min_walls = 150
		for _ in range(fix_attempts):
			num_floors = len([t for t in self.level.iter_tiles() if t.can_walk])
			num_walls = len([t for t in self.level.iter_tiles() if not t.can_walk])
			level_logger.debug("%d floors, %d walls)" % (num_floors, num_walls))
			self.log_level()

			if min_floors > num_floors or min_walls > num_walls:
				level_logger.debug("Trying to fix boring level:")
				mutator = self.random.choice(seed_mutators)
				mutator(self)
				if self.random.random() < brush_shift_chance:
					new_tileset = self.random.choice(all_biomes).tileset
					self.level.set_brush_tileset(new_tileset)
				self.log_level()
			else:
				break

		self.level.set_brush_tileset(None)

	def _calc_boss_radii(self):
		max_fly_radius = 0
		max_walk_radius = 0
		for b in self.bosses:
			if b.stationary:
				continue
			if b.flying:
				max_fly_radius = max(max_fly_radius, b.radius)
			else:
				max_walk_radius = max(max_walk_radius, b.radius)
		return max_fly_radius, max_walk_radius

	def _expand_corridors_for_bosses(self, max_fly_radius, max_walk_radius):
		# Ensure connectivity
		self.ensure_connectivity(chasm=False)
		self.ensure_connectivity(chasm=True)

		# Make sure the level is navigable for big monsters
		if max_fly_radius:
			level_logger.debug("Expanding flyable corridors to %d" % max_fly_radius)
			self.expand_to_radius(max_fly_radius, flying=True)
			self.log_level()
		elif max_walk_radius:
			level_logger.debug("Expanding walkable corridors to %d" % max_walk_radius)
			self.expand_to_radius(max_walk_radius, flying=False)
			self.log_level()

	def _uniformize_tile_decorations(self):
		# Uniformize floors and chasms
		floor_tiles = [t for t in self.level.iter_tiles() if t.is_floor()]
		if floor_tiles:
			first = floor_tiles[0]
			for t in floor_tiles:
				t.tileset = first.tileset
		
		chasm_tiles = [t for t in self.level.iter_tiles() if t.is_chasm]
		if chasm_tiles:
			first = chasm_tiles[0]
			for t in chasm_tiles:
				t.tileset = first.tileset

	def make_terrain(self):
		brush_shift_chance = self._get_brush_shift_chance()

		self._fill_base_terrain()
		self._apply_terrain_mutators(brush_shift_chance)
		self._fix_boring_level(brush_shift_chance)
		
		max_fly_radius, max_walk_radius = self._calc_boss_radii()
		self._expand_corridors_for_bosses(max_fly_radius, max_walk_radius)
		self._uniformize_tile_decorations()

	def tidy_border(self):
		# Count walls and edges on edge.
		# Make all edge floor tiles into most common type.
		level = self.level
		border_tiles = []
		for i in range(0, LEVEL_SIZE):
			border_tiles.extend([
				level.tiles[i][0], level.tiles[0][i],
				level.tiles[i][LEVEL_SIZE-1], level.tiles[LEVEL_SIZE-1][i]
			])

		walls = sum(1 for t in border_tiles if t.is_wall())
		chasms = sum(1 for t in border_tiles if t.is_chasm)

		for tile in border_tiles:
			if walls < chasms:
				level.make_chasm(tile.x, tile.y)
			else:
				level.make_wall(tile.x, tile.y)


	def _get_valid_spawn_points(self):
		points = [Point(x, y) for x in range(LEVEL_SIZE) for y in range(LEVEL_SIZE)]
		return [p for p in points if p not in self.corrupted_tiles and not self.level.get_unit_at(p.x, p.y)]

	def _find_spawn_points(self):
		self.empty_spawn_points = []
		self.wall_spawn_points = []
		for p in self._get_valid_spawn_points():
			if self.level.can_walk(p.x, p.y):
				self.empty_spawn_points.append(p)
			elif len(list(self.level.get_adjacent_points(p))) > 1:
				self.wall_spawn_points.append(p)

		self.random.shuffle(self.empty_spawn_points)
		self.random.shuffle(self.wall_spawn_points)
		self.level.start_pos = self.empty_spawn_points.pop()

	def _place_exits(self):
		for _ in range(self.num_exits):
			exit_loc = self.wall_spawn_points.pop()
			level_exit = Portal(self.make_child_generator())
			self.level.make_floor(exit_loc.x, exit_loc.y)
			self.level.add_prop(level_exit, exit_loc.x, exit_loc.y)

	def _get_boss_spawn_points(self, boss):
		if not boss.radius:
			return self.empty_spawn_points
			
		min_bound = boss.radius
		max_bound = LEVEL_SIZE - 1 - boss.radius
		points = [p for p in self.empty_spawn_points if min_bound <= p.x <= max_bound and min_bound <= p.y <= max_bound]
		return [p for p in points if all(self.level.get_unit_at(q.x, q.y) is None for q in self.level.get_points_in_ball(p.x, p.y, boss.radius, diag=True))]

	def _place_multitile_boss_body(self, boss, spawn_point):
		for p in boss.iter_occupied_points():
			if p == spawn_point: continue
			self.level.make_floor(p.x, p.y)
			if p in self.empty_spawn_points: self.empty_spawn_points.remove(p)
			if p in self.wall_spawn_points: self.wall_spawn_points.remove(p)

	def _place_bosses(self):
		sorted_bosses = sorted(self.bosses, key=lambda boss: boss.radius, reverse=True)
		for boss in sorted_bosses:
			if not self.empty_spawn_points:
				break

			possible_spawn_points = self._get_boss_spawn_points(boss)
			assert(possible_spawn_points)
			spawn_point = self.random.choice(possible_spawn_points)

			self.empty_spawn_points.remove(spawn_point)
			self.level.add_obj(boss, spawn_point.x, spawn_point.y)

			if boss.radius:
				self._place_multitile_boss_body(boss, spawn_point)

	def _place_items(self):
		for item in self.items:
			p = self.empty_spawn_points.pop()
			self.level.make_floor(p.x, p.y)
			prop = ItemPickup(item)
			self.level.add_prop(prop, p.x, p.y)

	def _place_shrine(self):
		if self.shrine:
			p = self.empty_spawn_points.pop()
			self.level.add_prop(self.shrine, p.x, p.y)

	def _place_xp(self):
		for _ in range(self.num_xp):
			if not self.empty_spawn_points: break
			spawn_point = self.empty_spawn_points.pop()
			pickup = ManaDot()
			self.level.add_prop(pickup, spawn_point.x, spawn_point.y)

	def _place_generators(self):
		for _ in range(self.num_generators):
			if not self.empty_spawn_points and not self.wall_spawn_points: break

			if self.wall_spawn_points:
				spawn_point = self.wall_spawn_points.pop()
			else:
				spawn_point = self.empty_spawn_points.pop()

			self.level.make_floor(spawn_point.x, spawn_point.y)

			spawner = self.random.choice([self.primary_spawn, self.secondary_spawn]) if self.secondary_spawn else self.primary_spawn

			obj = monster_spawner(spawner)
			self.level.add_obj(obj, spawn_point.x, spawn_point.y)

	def _place_monsters(self):
		for _ in range(self.num_monsters):
			if not self.empty_spawn_points: break
			if not self.primary_spawn and not self.secondary_spawn: break

			spawner = self.random.choice([self.primary_spawn, self.secondary_spawn]) if self.secondary_spawn else self.primary_spawn
			spawn_point = self.empty_spawn_points.pop()

			obj = spawner()
			self.level.add_obj(obj, spawn_point.x, spawn_point.y)

	def populate_level(self):
		self._find_spawn_points()
		self._place_exits()
		self._place_bosses()
		self._place_items()
		self._place_shrine()
		self._place_xp()
		self._place_generators()
		self._place_monsters()


def blue_starry_sky(level):
	environment = StarrySkyChasms(level)
	environment.colors = [
			Color(100, 180, 255),
			Color(100, 100, 155),
			Color(50,  150, 255),
			Color(100, 255, 255),
			Color(100, 120, 250)
		]
	environment.star_freq = .00125
	environment.star_lifetime = 400
	environment.star_lifetime_var = 200
	return environment

def red_starry_sky(level):
	environment = StarrySkyChasms(level)
	environment.colors = [
			Color(255,  0,  0),
			Color(200,  0,  0),
			Color(220,  0,  50),
			Color(255, 100, 100),
			Color(220, 50, 0)
		]
	environment.star_freq = .00125
	environment.star_lifetime = 400
	environment.star_lifetime_var = 200
	return environment

def yellow_starry_sky(level):
	environment = StarrySkyChasms(level)
	environment.colors = [
			Color(255, 255, 100),
			Color(255, 255, 0),
			Color(255, 255, 180),
			Color(255, 255, 60),
		]
	environment.star_freq = .00125
	environment.star_lifetime = 400
	environment.star_lifetime_var = 200
	return environment

def galaxy_core_sky(level):
	environment = StarrySkyChasms(level)
	environment.colors = [
			Color(255, 255, 100),
			Color(255, 255, 0),
			Color(255, 255, 50),
			Color(100, 180, 255),
			Color(50,  150, 255),
			Color(100, 255, 255),
			Color(100, 120, 250)
		]
	environment.star_freq = .01125
	environment.star_lifetime = 200
	environment.star_lifetime_var = 600
	return environment

def water_chasms(level):
	environment = LiquidChasms(level)
	return environment

def lava_chasms(level):
	
	environment = LiquidChasms(level)

	environment.wave_color = Color(64, 0, 0)
	environment.bg_min_color = Color(80, 0, 0)
	environment.bg_max_color = Color(150, 0, 0)

	return environment

def roll_environment(level, difficulty):
	environment = self.random.choice([blue_starry_sky, red_starry_sky, yellow_starry_sky])

	if difficulty == LAST_LEVEL:
		environment = galaxy_core_sky
	return environment(level)

# Make a list of all monsters variants ect
all_monsters = []
seen_monster_names = set()
all_monster_names = []

def record(monster):
	if monster.name not in seen_monster_names:
		all_monsters.append(monster)
		seen_monster_names.add(monster.name)

		if monster.has_buff(RespawnAs):
			record(monster.get_buff(RespawnAs).spawner())

def make_bestiary():
	for s, l in spawn_options:
		record(s())

	for r in rare_monsters:
		record(r[0]())

	for b in final_bosses:
		record(b())

	all_monsters.append(Mordred())

	test_level = Level(5, len(all_monsters)*5)
	i = 0
	for m in all_monsters:
		test_level.add_obj(m, 1, i)
		i += 5

	for m in all_monsters:
		all_monster_names.append(m.name)


if __name__ == "__main__":
	for i in range(1000):
		print('Generating level %d' % i)
		gen = LevelGenerator(difficulty=random.randint(1, 21))
		test_boss = Unit()
		test_boss.radius = 1
		test_boss.flying = True

		test_boss2 = Unit()
		test_boss2.radius = 1
		test_boss2.flying = False

		gen.make_level()