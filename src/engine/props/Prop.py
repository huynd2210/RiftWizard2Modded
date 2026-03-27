class Prop(object):

	def on_player_enter(self, player):
		pass

	def on_unit_enter(self, unit):
		pass

	def on_player_exit(self, player):
		pass

	def advance(self):
		pass

	def __reduce__(self):
		self.Sprite = None
		return object.__reduce__(self)
