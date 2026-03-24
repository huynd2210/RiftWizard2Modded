import math
from collections import namedtuple

Point = namedtuple("Point", "x y")

def distance(p1, p2, diag=False, euclidean=True):
	if diag:
		return max(abs(p1.x - p2.x), abs(p1.y - p2.y))
	if euclidean:
		return math.sqrt(math.pow((p1.x - p2.x), 2) + math.pow((p1.y - p2.y), 2))
	
	return abs(p1.x - p2.x) + abs(p1.y - p2.y)

def dot_product(x1, y1, x2, y2):
	return x1 * x2 + y1 * y2

# Returns the minimum angle between the lines AB and AC
def get_min_angle(A_x, A_y, B_x, B_y, C_x, C_y):
	AB_x = B_x - A_x
	AB_y = B_y - A_y
	AC_x = C_x - A_x
	AC_y = C_y - A_y

	len_AB = math.sqrt(dot_product(AB_x, AB_y, AB_x, AB_y))
	len_AC = math.sqrt(dot_product(AC_x, AC_y, AC_x, AC_y))

	# return 0 if 2 of the points are the same
	if len_AB == 0 or len_AC == 0:
		return 0

	cos_theta = dot_product(AB_x, AB_y, AC_x, AC_y) / (len_AB * len_AC)
	cos_theta = min(1.0, cos_theta)
	cos_theta = max(-1.0, cos_theta)
	
	theta = math.acos(cos_theta)
	return theta;

# Return the point adjacent to point 1 closest to point 2 
def get_cast_point(x1, y1, x2, y2):
	adjacents = []
	for xmod in [-1, 0, 1]:
		for ymod in [-1, 0, 1]:
			if xmod == ymod == 0:
				continue
			adjacents.append(Point(x1 + xmod, y1 + ymod))
	return min(adjacents, key=lambda p: distance(p, Point(x2, y2)))
