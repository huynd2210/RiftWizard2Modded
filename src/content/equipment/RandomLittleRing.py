from .common import *

class RandomLittleRing(Equipment):

	def __init__(self, prng, forced_tag_tup=None, forced_stat_tup=None):
		self.forced_stat_tup = forced_stat_tup
		self.forced_tag_tup = forced_tag_tup
		self.prng = prng
		Equipment.__init__(self)

	def on_init(self):
		
		tag, stat = None, None
			
		if self.forced_tag_tup:
			tag, tag_name = self.forced_tag_tup
		else:
			tag, tag_name, _ = self.prng.choices(ring_tags, weights=ring_tag_weights, k=1)[0]
		
		if self.forced_stat_tup:
			stat, stat_name, stat_amt = self.forced_stat_tup
		else:
			stat, stat_name, stat_amt, _ = self.prng.choices(ring_stats, weights=ring_stat_weights, k=1)[0]

		self.name = "%s %s" % (tag_name, stat_name.capitalize())

		if isinstance(stat_amt, int):
			self.tag_bonuses[tag][stat] = stat_amt
		else:
			self.tag_bonuses_pct[tag][stat] = int(stat_amt*100)

		self.slot = ITEM_SLOT_AMULET

		# Make icon
		self.asset_name = 'trinket_%s' % stat_name
		self.recolor_primary = tag.color

