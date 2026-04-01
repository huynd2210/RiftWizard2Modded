from Level import *
from Event import EventOnDamaged
from Buff import Buff

class ElectrocuteTracker(Buff):
    def __init__(self):
        Buff.__init__(self)
        self.name = "Electrocute Tracker"
        self.buff_type = BUFF_TYPE_NONE # Hidden
        self.stack_type = STACK_REPLACE
        self.instance_timestamps = []
        self.cooldown_until = -1

    def on_init(self):
        self.show_effect = False

class Electrocute(Upgrade):
    def on_init(self):
        self.name = "Electrocute"
        self.tags = [Tags.Lightning, Tags.Sorcery]
        self.level = 3
        self.description = ("If an enemy is hit by 3 instances of damage within 3 turns, they take [20_lightning:lightning] damage.\n"
                            "This can only happen once every 5 turns for each enemy.")
        self.global_triggers[EventOnDamaged] = self.on_damage

    def on_damage(self, evt):
        if evt.source == self:
            return
        
        # Only trigger on enemies
        if not are_hostile(self.owner, evt.unit):
            return

        # Get or apply tracker
        tracker = evt.unit.get_buff(ElectrocuteTracker)
        if not tracker:
            tracker = ElectrocuteTracker()
            evt.unit.apply_buff(tracker)
        
        curr_turn = self.owner.level.turn_no
        
        # Check cooldown
        if curr_turn < tracker.cooldown_until:
            return

        # Record instance
        tracker.instance_timestamps.append(curr_turn)
        
        # Filter window (last 3 turns: curr, curr-1, curr-2)
        window_start = curr_turn - 2
        tracker.instance_timestamps = [t for t in tracker.instance_timestamps if t >= window_start]
        
        if len(tracker.instance_timestamps) >= 3:
            # Proc!
            self.owner.level.deal_damage(evt.unit.x, evt.unit.y, 20, Tags.Lightning, self)
            tracker.cooldown_until = curr_turn + 6
            tracker.instance_timestamps = []
