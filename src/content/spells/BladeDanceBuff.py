from Level import *

class BladeDanceBuff(Buff):
    def __init__(self):
        Buff.__init__(self)
        self.name = "Blade Dance"
        self.stack_type = STACK_REPLACE
        self.buff_type = BUFF_TYPE_BLESS
        self.color = Color(255, 255, 255)
        self.asset = ['status', 'berserk']
        self.stacks = 0

    def on_init(self):
        self.description = "Each stack increases Blade Dance damage by 5."

    def get_tooltip(self):
        return "Blade Dance Stacks: %d" % self.stacks
