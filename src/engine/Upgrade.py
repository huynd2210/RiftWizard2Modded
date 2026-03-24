"""
Upgrade, Equipment, and SpellUpgrade classes.

These inherit from Buff, which is defined in Level.py.
Since Level.py imports this module after Buff is defined,
we can safely import Level here and subclass Level.Buff.
"""
import os
import Level as _Level
import Spell as _Spell
import Buff as _Buff

class Upgrade(_Buff.Buff):

	def __init__(self):
		_Buff.Buff.__init__(self)
		self.level = 0
		self.tags = []
		self.description = ""
		self.prereq = None
		self.on_init()
		self.keystone = False
		self.stack_type = _Buff.STACK_INTENSITY
		self.max_stacks = 1
		self.buff_type = _Buff.BUFF_TYPE_PASSIVE
		self.shrine_name = None

	def fmt_dict(self):
		d = {}
		for stat in _Spell.stat_names:
			if hasattr(self, stat):
				d[stat] = self.get_stat(stat)
		return d

	def get_stat(self, attr, base=None):
		if base is None:
			base = getattr(self, attr, 0)
		if self.owner:
			return self.owner.get_stat(base, self, attr)
		else:
			return base

class Equipment(_Buff.Buff):

	def __init__(self):

		self.slot = -1
		self.level = 0
		self.asset_name = None
		self.recolor_primary = False
		self.recolor_secondary = False

		_Buff.Buff.__init__(self)
		
		self.buff_type = _Buff.BUFF_TYPE_ITEM
		self.stack_type = _Buff.STACK_INTENSITY  # Allow multiples of same item to stack

	def __str__(self):
		return "Equipment: %s" % self.name

	def get_asset(self):
		asset = ['tiles', 'items', 'equipment', self.name.lower().replace(' ', '_') if not self.asset_name else self.asset_name]
		# use generic trinket asset if specific asset is not present
		if not os.path.exists(os.path.join('rl_data', *asset) + '.png'):

			if self.slot == _Level.ITEM_SLOT_AMULET:
				asset = ['tiles', 'items', 'equipment', 'generic_amulet']
			if self.slot == _Level.ITEM_SLOT_STAFF:
				asset = ['tiles', 'items', 'equipment', 'generic_staff']
			if self.slot == _Level.ITEM_SLOT_BOOTS:
				asset = ['tiles', 'items', 'equipment', 'generic_boots']
			if self.slot == _Level.ITEM_SLOT_ROBE:
				asset = ['tiles', 'items', 'equipment', 'generic_robe']
			if self.slot == _Level.ITEM_SLOT_HEAD:
				asset = ['tiles', 'items', 'equipment', 'generic_hat']
		return asset

	def get_extra_examine_tooltips(self):
		return None

class SpellUpgrade(Upgrade):

	def __init__(self, spell, attribute, amount, level=1, tags=None, name=None, desc=None, exc_class=None):
		Upgrade.__init__(self)
		self.spell = type(spell)
		self.attribute = attribute.replace('_', ' ')
		self.spell_bonuses[type(spell)][attribute] = amount
		self.name = name if name else _Spell.format_attr(attribute)
		self.tags = tags if tags else list(spell.tags)
		self.description = desc
		self.prereq = spell
		self.level = level
		self.amount = amount
		self.exc_class = exc_class
