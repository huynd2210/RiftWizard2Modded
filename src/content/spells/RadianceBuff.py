from Level import *

class RadianceBuff(Buff):
    def __init__(self):
        Buff.__init__(self)
        self.name = "Radiance"
        self.buff_type = BUFF_TYPE_CURSE
        self.stack_type = STACK_REPLACE
        self.color = Tags.Holy.color
        self.asset = ['status', 'soulpower'] # Brighter icon for radiance
        self.stacks = 0

    def on_init(self):
        self.description = "If current HP is less than or equal to the number of Radiance stacks, the unit dies."

    def get_tooltip(self):
        return "Radiance Stacks: %d" % self.stacks
