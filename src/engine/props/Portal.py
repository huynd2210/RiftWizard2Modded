from Color import Color
from Item import Sprite
from .Prop import Prop
import Level as _Level
from Level import LAST_LEVEL, TEAM_PLAYER

class Portal(Prop):
	def __init__(self, level_gen_params, reroll=False):
		self.sprite = Sprite(chr(25), Color(160, 160, 160))
		self.name = "Rift"
		self.level_gen_params = level_gen_params
		self.description = level_gen_params.get_description()
		self.next_level = None
		self.locked = True
		self.reroll = reroll

		self.asset = ['tiles', 'portal', 'dormant_portal']

	def on_player_enter(self, player):
		if self.reroll:
			self.next_level = None
			
		if not self.locked:
			self.level.cur_portal = self

	def advance(self):
		if self.level.gen_params.difficulty == LAST_LEVEL:
			self.level.show_effect(self.x, self.y, _Level.Tags.Arcane)
			self.level.remove_prop(self)

		if all(u.team == TEAM_PLAYER for u in self.level.units):
			self.unlock()

	def unlock(self):
		self.locked = False
		self.sprite.color = Color(255, 50, 255)

		self.asset = ['tiles', 'portal', 'active_portal']
