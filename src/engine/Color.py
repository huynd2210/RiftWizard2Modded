import random

def tween(start, end, t):
	return (1 - t) * start + t * end

class Color:
	def __init__(self, r=255, g=255, b=255):
		self.r = int(r)
		self.g = int(g)
		self.b = int(b)

	def __hash__(self):
		return hash((self.r, self.b, self.g))

	def __eq__(self, other):
		return self.r == other.r and self.g == other.g and self.b == other.b

	def __str__(self):
		return "<Color %d %d %d>" % (self.r, self.g, self.b)

	def to_tup(self):
		return (self.r, self.g, self.b)

def random_color(min=0, max=255):
	return Color(random.randint(min, max), random.randint(min, max), random.randint(min, max))

def tween_color(start, end, t):
	return Color(
			tween(start.r, end.r, t),
			tween(start.g, end.g, t),
			tween(start.b, end.b, t)
		)

COLOR_BLACK = Color(0, 0, 0)
COLOR_ARTIFACT = Color(252, 186, 3)
COLOR_CONSUMABLE = Color(31, 255, 75)
COLOR_MANA = Color(125, 125, 255)
COLOR_OMEGA = Color(255, 217, 102)

COLOR_DAMAGE = Color(215, 0, 0)
COLOR_CHARGES = Color(255, 128, 0)
COLOR_RANGE = Color(180, 100, 255)

COLOR_SHIELD = Color(77, 253, 252)
