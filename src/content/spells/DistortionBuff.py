from Level import *

class DistortionMarkProp(Prop):
    def __init__(self, owner):
        # Prop has no __init__
        self.name = "Distortion Mark"
        self.asset = ['tiles', 'items', 'animated', 'mana_orb']
        self.owner = owner

class DistortionBuff(Buff):
    def __init__(self, x, y, prop):
        Buff.__init__(self)
        self.return_x = x
        self.return_y = y
        self.prop = prop

    def on_init(self):
        self.name = "Distortion Mark"
        self.buff_type = BUFF_TYPE_BLESS
        self.stack_type = STACK_REPLACE
        self.color = Tags.Arcane.color
        self.asset = ['status', 'stun'] # existing asset

    def on_unapplied(self):
        if self.prop and self.prop.level:
            self.prop.level.remove_obj(self.prop)
