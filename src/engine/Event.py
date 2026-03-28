from collections import namedtuple, defaultdict

EventOnSpellCast = namedtuple("EventOnSpellCast", "spell caster x y pay_costs")
EventOnItemUsed = namedtuple("EventOnItemUsed", "unit item")
EventOnDeath = namedtuple("EventOnDeath", "unit damage_event")
EventOnPropEnter = namedtuple("EventOnPropEnter", "unit prop")
EventOnPreDamaged = namedtuple("EventOnPreDamaged", "unit damage unresisted_damage damage_type source")
EventOnDamaged = namedtuple("EventOnDamaged", "unit damage damage_type source")
EventOnHealed = namedtuple("EventOnHealed", "unit heal source")
EventOnItemPickup = namedtuple("EventOnItemPickup", "item")
EventOnBuffApply = namedtuple("EventOnBuffApply", "buff unit")
EventOnBuffRemove = namedtuple("EventOnBuffRemove", "buff unit")
EventOnMoved = namedtuple("EventOnMoved", "unit x y teleport")
EventOnUnitAdded = namedtuple("EventOnUnitAdded", "unit")
EventOnUnitPreAdded = namedtuple("EventOnUnitPreAdded", "unit")
EventOnPass = namedtuple("EventOnPass", "unit")
EventOnSpendHP = namedtuple("EventOnSpendHP", "unit hp")
EventOnShieldRemoved = namedtuple("EventOnShieldRemoved", "unit")

class EventHandler():
	# A system for dynamically registering and unregistering from global or entity scoped events
	# This is meant for flexible content like spells and buffs
	# Global game rules should not use dynamic subscriptions, they should be static in code.
	# We only need this because iterating over every buff on every character every time anything happened would be impractical

	def __init__(self):
		self._queue = []
		self._handlers = defaultdict(lambda : defaultdict(list))

	def __getstate__(self):
		# Rebuild handlers without UI objects (sprites, ect)
		# UI objects are recreated on load and will re-register themselves
		new_handlers = defaultdict(lambda : defaultdict(list))
		for evt_type, entities in self._handlers.items():
			for entity, handlers in entities.items():
				for h in handlers:
					if not self._is_ui_handler(h):
						new_handlers[evt_type][entity].append(h)
		
		state = self.__dict__.copy()
		state['_handlers'] = new_handlers
		return state

	def _is_ui_handler(self, handler):
		if hasattr(handler, '__self__'):
			obj = handler.__self__
			module = obj.__class__.__module__
			return (module.startswith('ui') or 
					module.startswith('view') or 
					module == 'sprite' or 
					module == 'visual_effects')
		return False

	def register_global_trigger(self, event_type, handler):
		assert(isinstance(event_type, type))
		self._handlers[event_type][None].append(handler)

	def unregister_global_trigger(self, event_type, handler):
		assert(isinstance(event_type, type))
		self._handlers[event_type][None].remove(handler)

	def register_entity_trigger(self, event_type, entity, handler):
		assert(isinstance(event_type, type))
		self._handlers[event_type][entity].append(handler)

	def unregister_entity_trigger(self, event_type, entity, handler):
		assert(isinstance(event_type, type))
		self._handlers[event_type][entity].remove(handler)

	def raise_event(self, event, entity=None):
		# Record state of list once to ignore changes to the list caused by subscriptions
		event_type = type(event)
		if entity:
			for handler in list(self._handlers[event_type][entity]):
				handler(event)

		for handler in list(self._handlers[event_type][None]):
			handler(event)
