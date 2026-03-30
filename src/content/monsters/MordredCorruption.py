from Level import *

from CommonContent import *

import random




class MordredCorruption(Spell):

	def on_init(self):
		self.name = "Planar Interposition"
		self.description = "Mix the current realm with another.\nFriends and foes may be left behind, Mordred and the Wizard will always remain."
		self.cool_down = 13
		self.range = 0
		self.num_exits = 0
		self.forced_difficulty = None
		self.kill_enemies = False

	def cast(self, x, y):

		gen_params = self.caster.level.gen_params.make_child_generator(difficulty=self.forced_difficulty or self.caster.level.level_no)		
		gen_params.num_exits = self.num_exits
		gen_params.num_monsters = 25
		new_level = gen_params.make_level()

		# For the new level, pick some swaths of it.
		# For each tile in that swath, transport the tile and its contents to the new level
		# For units, remove then add them to make event subscriptions work...?
		chance = random.random() * .5 + .1
		targets = []

		num_portals = len(list(t for t in self.caster.level.iter_tiles() if isinstance(t.prop, Portal)))

		for i in range(len(new_level.tiles)):
			for j in range(len(new_level.tiles)):
				if random.random() > chance:
					if isinstance(self.caster.level.tiles[i][j].prop, Portal):
						if num_portals <= 1:
							continue
						else:
							num_portals -= 1
					targets.append((i, j))
		random.shuffle(targets)

		for i, j in targets:
			
			old_unit = self.caster.level.get_unit_at(i, j)
			# Do not corrupt out the player, their summons, mordred, or the caster (who)
			if old_unit:
				# Do not destroy mordred or the wizard
				if old_unit.is_player_controlled or old_unit.name == "Mordred":
					continue

				# Only kill enemies if you have the kill enemis property (aka consumable does this mordred does not)
				if are_hostile(old_unit, self.caster) and not self.kill_enemies:
					continue

			if old_unit:
				old_unit.kill(trigger_death_event=False)

			new_tile = new_level.tiles[i][j]

			calc_glyph = random.choice([True, True, False])
			if new_tile.is_chasm:
				self.caster.level.make_chasm(i, j, calc_glyph=calc_glyph)
			elif new_tile.is_floor():
				self.caster.level.make_floor(i, j, calc_glyph=calc_glyph)
			else:
				self.caster.level.make_wall(i, j, calc_glyph=calc_glyph)
			
			cur_tile = self.caster.level.tiles[i][j]				
			cur_tile.tileset = new_tile.tileset
			cur_tile.water = new_tile.water
			cur_tile.sprites = None

			unit = new_tile.unit

			if unit:
				new_level.remove_obj(unit)
			if unit and self.caster.level.can_stand(i, j, unit):
				self.caster.level.add_obj(unit, i, j)

			prop = new_tile.prop
			if prop:
				old_prop = cur_tile.prop
				if old_prop:
					self.caster.level.remove_prop(old_prop)
				self.caster.level.add_prop(prop, i, j)

			# Remove props from chasms and walls
			if cur_tile.prop and not cur_tile.is_floor():
				self.caster.level.remove_prop(cur_tile.prop)

			self.caster.level.show_effect(i, j, Tags.Translocation)
			if random.random() < .25:
				yield
		yield


from .Mordred import Mordred
