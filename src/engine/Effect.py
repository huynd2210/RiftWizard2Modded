from Color import tween_color

class Effect(object):
	def __init__(self, x, y, start_color, end_color, frames):
		self.x = x
		self.y = y
		self.start_color = start_color
		self.end_color = end_color
		self.color = start_color
		self.frames = frames
		self.frames_left = frames
		self.minor = False
		self.speed = 1

	def advance(self):
		t = (self.frames - self.frames_left) / float(self.frames)
		self.color = tween_color(self.start_color, self.end_color, t)
		self.frames_left = self.frames_left - 1

	def __reduce__(self):
		assert(False)


class Cloud():
	def __init__(self):
		self.is_player_controlled = False
		self.is_alive = True
		self.asset = None
		pass

	def advance(self):
		self.duration -= 1
		self.on_advance()
		if self.duration <= 0 and self.is_alive:
			self.kill()
		return True

	def kill(self):
		assert(self.is_alive)
		self.on_expire()
		self.level.remove_obj(self)
		self.is_alive = False

	def can_be_replaced_by(self, new_cloud):
		return True

	def on_advance(self):
		pass

	def on_expire(self):
		pass

	def on_unit_enter(self, unit):
		pass

	def on_damage(self, dtype):
		pass
