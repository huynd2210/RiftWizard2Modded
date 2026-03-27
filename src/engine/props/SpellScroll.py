from .Prop import Prop
from Level import EventOnItemPickup

class SpellScroll(Prop):

	def __init__(self, spell):
		self.spell = spell
		self.name = 'Scroll: %s' % spell.name
		self.description = 'Learn %s for free' % spell.name
		self.asset = ['tiles', 'library', 'library_white']

	def on_player_enter(self, player):
		if self.spell not in player.spells:
			player.add_spell(self.spell)
			self.level.remove_prop(self)
			self.level.event_manager.raise_event(EventOnItemPickup(self), player)
